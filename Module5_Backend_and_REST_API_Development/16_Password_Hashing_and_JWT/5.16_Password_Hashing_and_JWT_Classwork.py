"""
Unit 5.16 — Password Hashing and JWT Basics
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Hash and verify passwords with pwdlib (Argon2)
  • Create and verify JWTs with PyJWT, including expiry
  • Build register, login and protected routes
  • Authorise by role from a token claim

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" "pwdlib[argon2]" pyjwt
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import os
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from pydantic import BaseModel, EmailStr, Field

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

# A1. Password hashing (Argon2 via pwdlib). Store only hashes.
password_hash = PasswordHash.recommended()


def hash_password(plain: str) -> str:
    return password_hash.hash(plain)


def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)


# A2. JWT settings — SECRET_KEY must come from the environment in real projects.
#     Generate one with:  python -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-secret-change-me-0123456789abcdef")
ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = 30


def create_access_token(email: str, role: str, minutes: int = ACCESS_TOKEN_MINUTES) -> str:
    now = datetime.now(timezone.utc)
    payload = {"sub": email, "role": role, "iat": now, "exp": now + timedelta(minutes=minutes)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])   # checks signature AND exp


# A3. Users and schemas
class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str = Field(min_length=8)


class UserOut(BaseModel):
    email: EmailStr
    name: str
    role: str


USERS: dict[str, dict] = {
    "asha@upsynz.com": {"email": "asha@upsynz.com", "name": "Asha", "role": "admin",
                        "hashed_password": hash_password("admin12345")},
}

app = FastAPI(title="Hashing & JWT")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.post("/register", response_model=UserOut, status_code=201)
def register(data: UserCreate):
    if data.email in USERS:
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
    USERS[data.email] = {"email": data.email, "name": data.name, "role": "student",
                         "hashed_password": hash_password(data.password)}
    return USERS[data.email]          # response_model hides hashed_password


# A4. Login: verify the hash, then issue a signed token.
@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = USERS.get(form.username)
    if not user or not verify_password(form.password, user["hashed_password"]):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Incorrect email or password",
                            headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": create_access_token(user["email"], user["role"]), "token_type": "bearer"}


# A5. Every protected request: decode and verify the token.
def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        payload = decode_token(token)
    except jwt.ExpiredSignatureError:
        raise HTTPException(401, "Token expired", headers={"WWW-Authenticate": "Bearer"})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})
    user = USERS.get(payload["sub"])
    if user is None:
        raise HTTPException(401, "User no longer exists")
    return user


@app.get("/me", response_model=UserOut)
def me(user: Annotated[dict, Depends(get_current_user)]):
    return user


@app.get("/admin/users", response_model=list[UserOut])
def all_users(user: Annotated[dict, Depends(get_current_user)]):
    if user["role"] != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admins only")
    return list(USERS.values())


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Show that the same password hashes differently each time (salt).
@app.get("/demo/hashing")
def hashing_demo():
    h1, h2 = hash_password("secret123"), hash_password("secret123")
    return {"same_hash": h1 == h2, "verify_correct": verify_password("secret123", h1),
            "verify_wrong": verify_password("Secret123", h1), "algorithm": h1.split("$")[1]}


# Exercise 2: The JWT payload is NOT secret — anyone can read it without the key.
@app.get("/demo/readable-payload")
def readable_payload():
    token = create_access_token("demo@upsynz.com", "student")
    unverified = jwt.decode(token, options={"verify_signature": False})
    return {"parts": token.count(".") + 1, "sub": unverified["sub"], "role": unverified["role"]}


# Exercise 3: An expired token is rejected.
@app.get("/demo/expired")
def expired_demo():
    old = create_access_token("asha@upsynz.com", "admin", minutes=-1)
    try:
        decode_token(old)
        return {"accepted": True}
    except jwt.ExpiredSignatureError:
        return {"accepted": False, "reason": "ExpiredSignatureError"}


# Exercise 4: POST /change-password for the logged-in user.
class PasswordChange(BaseModel):
    old_password: str
    new_password: str = Field(min_length=8)


@app.post("/change-password")
def change_password(data: PasswordChange, user: Annotated[dict, Depends(get_current_user)]):
    if not verify_password(data.old_password, user["hashed_password"]):
        raise HTTPException(400, "Old password is incorrect")
    user["hashed_password"] = hash_password(data.new_password)
    return {"message": "Password changed"}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Why hash passwords instead of encrypting them?
# Answer: Hashes are one-way: even the server can't recover the password — it
# can only verify a guess.
#
# Q2. Why does the same password give different hashes?
# Answer: A random salt is added each time.
#
# Q3. Name the three parts of a JWT.
# Answer: Header, payload and signature.
#
# Q4. Is the JWT payload secret?
# Answer: No — anyone can decode it. The signature only proves it hasn't been
# changed.
#
# Q5. What does the exp claim do?
# Answer: Makes the token invalid after that time; jwt.decode raises
# ExpiredSignatureError.
#
# ============================================================================
# SUMMARY
#   • Store slow, salted hashes (Argon2/bcrypt), never passwords.
#   • JWT = signed header.payload.signature with an expiry.
#   • /token verifies the password and issues a token; get_current_user verifies the token.
#   • Use claims like role for authorisation; keep SECRET_KEY in the environment.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/register', {'json': {'email': 'ravi@upsynz.com', 'name': 'Ravi', 'password': 'student123'}}),
    ('POST', '/register', {'json': {'email': 'ravi@upsynz.com', 'name': 'Ravi', 'password': 'student123'}}),
    ('POST', '/register', {'json': {'email': 'kavin@upsynz.com', 'name': 'Kavin', 'password': 'short'}}),
    ('POST', '/token', {'data': {'username': 'ravi@upsynz.com', 'password': 'wrong-password'}}),
    ('POST', '/token', {'data': {'username': 'ravi@upsynz.com', 'password': 'student123'}}),
    ('GET', '/me', {'auth': True}),
    ('GET', '/admin/users', {'auth': True}),
    ('GET', '/me', {'headers': {'Authorization': 'Bearer not-a-real-token'}}),
    ('POST', '/change-password', {'auth': True, 'json': {'old_password': 'nope', 'new_password': 'newpassword1'}}),
    ('POST', '/token', {'data': {'username': 'asha@upsynz.com', 'password': 'admin12345'}}),
    ('GET', '/admin/users', {'auth': True}),
    ('GET', '/demo/hashing', {}),
    ('GET', '/demo/readable-payload', {}),
    ('GET', '/demo/expired', {}),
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
#   POST /register  ->  201
#       {"email":"ravi@upsynz.com","name":"Ravi","role":"student"}
#   POST /register  ->  409
#       {"detail":"Email already registered"}
#   POST /register  ->  422
#       {"detail":[{"type":"string_too_short","loc":["body","password"],"msg":"String should have at least 8 characters","input":"short","ctx":{"min_length":8}}]}
#   POST /token  ->  401
#       {"detail":"Incorrect email or password"}
#   POST /token  ->  200
#       {"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJyYXZpQHVwc3luei5jb20iLCJyb2xlIjoic3R1ZGVudCIsImlhdCI6MTc5NDM2ODA1OSwiZXhwIjoxNzk0MzY5ODU5fQ.grJC5w5yRkcTcAGMp3dIbkfvwnn1pcbSHBwZoOXV9Zo","token_type":"bearer"}
#   GET /me  ->  200
#       {"email":"ravi@upsynz.com","name":"Ravi","role":"student"}
#   GET /admin/users  ->  403
#       {"detail":"Admins only"}
#   GET /me  ->  401
#       {"detail":"Could not validate credentials"}
#   POST /change-password  ->  400
#       {"detail":"Old password is incorrect"}
#   POST /token  ->  200
#       {"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhc2hhQHVwc3luei5jb20iLCJyb2xlIjoiYWRtaW4iLCJpYXQiOjE3OTQzNjgwNTksImV4cCI6MTc5NDM2OTg1OX0.2dyXRWht3xd5rAyJrjvsBfSnnN1WDilWJmiiIyXtNWc","token_type":"bearer"}
#   GET /admin/users  ->  200
#       [{"email":"asha@upsynz.com","name":"Asha","role":"admin"},{"email":"ravi@upsynz.com","name":"Ravi","role":"student"}]
#   GET /demo/hashing  ->  200
#       {"same_hash":false,"verify_correct":true,"verify_wrong":false,"algorithm":"argon2id"}
#   GET /demo/readable-payload  ->  200
#       {"parts":3,"sub":"demo@upsynz.com","role":"student"}
#   GET /demo/expired  ->  200
#       {"accepted":false,"reason":"ExpiredSignatureError"}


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
