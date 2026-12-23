"""
Unit 5.15 — Authentication Fundamentals
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Distinguish authentication (401) from authorisation (403)
  • Protect routes with an API key header
  • Write get_current_user and role-check dependencies
  • Use the Authorize button in /docs

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import os
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Security, status
from fastapi.security import APIKeyHeader, OAuth2PasswordBearer, OAuth2PasswordRequestForm

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Authentication Basics")

# A1. API key authentication — for partner systems calling your API.
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
VALID_KEYS = {os.environ.get("PARTNER_KEY", "dev-key-123")}


def require_api_key(key: str | None = Security(api_key_header)):
    if key not in VALID_KEYS:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid or missing API key")
    return key


@app.get("/partner/reports", dependencies=[Depends(require_api_key)])
def partner_report():
    return {"enrollments_this_month": 128}


# A2. Token authentication (simplified). Unit 5.16 replaces the plain passwords
#     with hashes and the fake tokens with signed JWTs.
USERS = {
    "asha@upsynz.com": {"name": "Asha", "password": "admin123", "role": "admin"},
    "ravi@upsynz.com": {"name": "Ravi", "password": "student123", "role": "student"},
}
TOKENS: dict[str, str] = {}           # token -> email
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = USERS.get(form.username)
    if not user or user["password"] != form.password:
        # Same message for wrong email OR wrong password — don't help attackers.
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Incorrect email or password",
                            headers={"WWW-Authenticate": "Bearer"})
    token = f"fake-token-{form.username}"
    TOKENS[token] = form.username
    return {"access_token": token, "token_type": "bearer"}


# A3. AUTHENTICATION dependency: who is calling? (401 if unknown)
def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    email = TOKENS.get(token)
    if email is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token",
                            headers={"WWW-Authenticate": "Bearer"})
    return {"email": email, **{k: v for k, v in USERS[email].items() if k != "password"}}


# A4. AUTHORISATION dependency: is this user allowed? (403 if not)
def require_admin(user: Annotated[dict, Depends(get_current_user)]) -> dict:
    if user["role"] != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admins only")
    return user


@app.get("/me")
def me(user: Annotated[dict, Depends(get_current_user)]):
    return user


@app.delete("/courses/{course_id}", status_code=204)
def delete_course(course_id: int, admin: Annotated[dict, Depends(require_admin)]):
    return None


@app.get("/courses")
def public_courses():                     # no dependency -> public
    return [{"id": 1, "title": "Python Basics"}]


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: POST /logout that invalidates the caller's token.
@app.post("/logout")
def logout(token: Annotated[str, Depends(oauth2_scheme)], user: Annotated[dict, Depends(get_current_user)]):
    TOKENS.pop(token, None)
    return {"message": f"Goodbye, {user['name']}"}


# Exercise 2: A generic role checker usable for any role.
def require_role(role: str):
    def checker(user: Annotated[dict, Depends(get_current_user)]):
        if user["role"] != role:
            raise HTTPException(status.HTTP_403_FORBIDDEN, f"Requires role: {role}")
        return user
    return checker


@app.get("/student/dashboard")
def student_dashboard(user: Annotated[dict, Depends(require_role("student"))]):
    return {"welcome": user["name"], "enrolled_courses": 2}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Authentication or authorisation: 'only admins can delete'?
# Answer: Authorisation.
#
# Q2. What status code means 'we don't know who you are'?
# Answer: 401 Unauthorized.
#
# Q3. What status code means 'you are known but not allowed'?
# Answer: 403 Forbidden.
#
# Q4. Why give the same error for a wrong email and a wrong password?
# Answer: So attackers can't discover which emails are registered.
#
# Q5. How does a route become protected?
# Answer: By depending on get_current_user (or a role checker) with Depends().
#
# ============================================================================
# SUMMARY
#   • Authentication = who (401); authorisation = what (403).
#   • API keys suit partner systems; tokens suit users.
#   • get_current_user authenticates; role dependencies authorise.
#   • Protected routes simply list the dependency.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/courses', {}),
    ('GET', '/partner/reports', {}),
    ('GET', '/partner/reports', {'headers': {'X-API-Key': 'dev-key-123'}}),
    ('GET', '/me', {}),
    ('POST', '/token', {'data': {'username': 'asha@upsynz.com', 'password': 'wrong'}}),
    ('POST', '/token', {'data': {'username': 'ravi@upsynz.com', 'password': 'student123'}}),
    ('GET', '/me', {'auth': True}),
    ('DELETE', '/courses/1', {'auth': True}),
    ('GET', '/student/dashboard', {'auth': True}),
    ('POST', '/token', {'data': {'username': 'asha@upsynz.com', 'password': 'admin123'}}),
    ('DELETE', '/courses/1', {'auth': True}),
    ('GET', '/student/dashboard', {'auth': True}),
    ('POST', '/logout', {'auth': True}),
    ('GET', '/me', {'auth': True}),
]


def demo():
    from fastapi.testclient import TestClient
    pass
    token = None
    with TestClient(app, raise_server_exceptions=False) as client:
        for method, url, options in DEMO_CALLS:
            options = dict(options)
            if options.pop("auth", False) and token:
                options.setdefault("headers", {})["Authorization"] = f"Bearer {token}"
            response = client.request(method, url, **options)
            print(f"{method} {url}  ->  {response.status_code}")
            if response.content:
                text = response.text if len(response.text) <= 300 else response.text[:300] + " ..."
                print("    " + text)
            try:
                token = response.json().get("access_token", token)
            except Exception:
                pass


# Expected output of:  python <this file> demo
#   GET /courses  ->  200
#       [{"id":1,"title":"Python Basics"}]
#   GET /partner/reports  ->  401
#       {"detail":"Invalid or missing API key"}
#   GET /partner/reports  ->  200
#       {"enrollments_this_month":128}
#   GET /me  ->  401
#       {"detail":"Not authenticated"}
#   POST /token  ->  401
#       {"detail":"Incorrect email or password"}
#   POST /token  ->  200
#       {"access_token":"fake-token-ravi@upsynz.com","token_type":"bearer"}
#   GET /me  ->  200
#       {"email":"ravi@upsynz.com","name":"Ravi","role":"student"}
#   DELETE /courses/1  ->  403
#       {"detail":"Admins only"}
#   GET /student/dashboard  ->  200
#       {"welcome":"Ravi","enrolled_courses":2}
#   POST /token  ->  200
#       {"access_token":"fake-token-asha@upsynz.com","token_type":"bearer"}
#   DELETE /courses/1  ->  204
#   GET /student/dashboard  ->  403
#       {"detail":"Requires role: student"}
#   POST /logout  ->  200
#       {"message":"Goodbye, Asha"}
#   GET /me  ->  401
#       {"detail":"Invalid token"}


if __name__ == "__main__":
    import sys
    modes = globals().get("MODES", {})
    if sys.argv[1:2] == ["demo"]:
        demo()
    elif sys.argv[1:2] and sys.argv[1] in modes:
        modes[sys.argv[1]]()
    else:
        import uvicorn
        print("API running — open http://127.0.0.1:8000/docs  (press Ctrl+C to stop)")
        uvicorn.run(app, host="127.0.0.1", port=8000)
