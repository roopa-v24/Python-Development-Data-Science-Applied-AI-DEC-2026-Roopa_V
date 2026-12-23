"""
Unit 5.18 — API Testing using Postman
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Run an API to test with Postman
  • Import a ready-made collection and environment
  • Write Postman tests and save tokens with scripts
  • Run a whole collection with the Collection Runner

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" "pwdlib[argon2]" pyjwt
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import json
import os
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from pydantic import BaseModel, Field

# ============================================================================
# PART A — THE API WE WILL TEST
#   Start it:  python <this file>      (keep it running while you use Postman)
# ============================================================================

password_hash = PasswordHash.recommended()
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-secret-change-me-0123456789abcdef")
USERS = {"asha@upsynz.com": password_hash.hash("admin12345")}
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

app = FastAPI(title="Course API for Postman")


class CourseIn(BaseModel):
    title: str = Field(min_length=3)
    level: str = "beginner"
    price: float = Field(gt=0)


DB: dict[int, dict] = {1: {"id": 1, "title": "Python Basics", "level": "beginner", "price": 2999.0}}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    hashed = USERS.get(form.username)
    if not hashed or not password_hash.verify(form.password, hashed):
        raise HTTPException(401, "Incorrect email or password")
    exp = datetime.now(timezone.utc) + timedelta(minutes=30)
    return {"access_token": jwt.encode({"sub": form.username, "exp": exp}, SECRET_KEY, algorithm="HS256"),
            "token_type": "bearer"}


def current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])["sub"]
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Could not validate credentials")


@app.get("/courses")
def list_courses():
    return list(DB.values())


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    if course_id not in DB:
        raise HTTPException(404, "Course not found")
    return DB[course_id]


@app.post("/courses", status_code=201)
def create_course(data: CourseIn, user: Annotated[str, Depends(current_user)]):
    new_id = max(DB, default=0) + 1
    DB[new_id] = {"id": new_id, **data.model_dump()}
    return DB[new_id]


@app.patch("/courses/{course_id}")
def update_course(course_id: int, changes: dict, user: Annotated[str, Depends(current_user)]):
    course = get_course(course_id)
    course.update({k: v for k, v in changes.items() if k in ("title", "level", "price")})
    return course


@app.delete("/courses/{course_id}", status_code=204)
def delete_course(course_id: int, user: Annotated[str, Depends(current_user)]):
    get_course(course_id)
    del DB[course_id]
    return Response(status_code=204)


# ============================================================================
# PART B — POSTMAN COLLECTION AND ENVIRONMENT
#   python <this file> postman
#   creates two files you can import into Postman (File → Import):
#     Upsynz_Course_API.postman_collection.json
#     Upsynz_Local.postman_environment.json
# ============================================================================

def _request(name, method, path, tests, body=None, form=None, auth=False):
    url = "{{base_url}}" + path
    req = {"method": method, "header": [], "url": {"raw": url, "host": ["{{base_url}}"],
                                                 "path": [p for p in path.strip("/").split("/") if p]}}
    if body is not None:
        req["body"] = {"mode": "raw", "raw": json.dumps(body, indent=2), "options": {"raw": {"language": "json"}}}
    if form is not None:
        req["body"] = {"mode": "urlencoded", "urlencoded": [{"key": k, "value": v} for k, v in form.items()]}
    if auth:
        req["auth"] = {"type": "bearer", "bearer": [{"key": "token", "value": "{{token}}", "type": "string"}]}
    return {"name": name, "request": req,
            "event": [{"listen": "test", "script": {"type": "text/javascript", "exec": tests}}]}


def status_test(code):
    return [f'pm.test("Status is {code}", function () {{', f"    pm.response.to.have.status({code});", "});"]


def write_postman_files(folder="."):
    items = [
        _request("1. Login (save token)", "POST", "/token",
                 status_test(200) + ["const body = pm.response.json();",
                                     'pm.test("Token returned", function () { pm.expect(body.access_token).to.be.a("string"); });',
                                     'pm.environment.set("token", body.access_token);'],
                 form={"username": "asha@upsynz.com", "password": "admin12345"}),
        _request("2. List courses", "GET", "/courses",
                 status_test(200) + ['pm.test("Returns a list", function () { pm.expect(pm.response.json()).to.be.an("array"); });']),
        _request("3. Create course (auth)", "POST", "/courses",
                 status_test(201) + ["const c = pm.response.json();",
                                     'pm.test("Has id and title", function () { pm.expect(c).to.have.property("id"); pm.expect(c.title).to.eql("FastAPI Essentials"); });',
                                     'pm.environment.set("course_id", c.id);'],
                 body={"title": "FastAPI Essentials", "level": "intermediate", "price": 3499}, auth=True),
        _request("4. Create course without token", "POST", "/courses", status_test(401),
                 body={"title": "Should fail", "price": 100}),
        _request("5. Invalid body", "POST", "/courses", status_test(422), body={"title": "No", "price": -1}, auth=True),
        _request("6. Get created course", "GET", "/courses/{{course_id}}",
                 status_test(200) + ['pm.test("Correct course", function () { pm.expect(pm.response.json().id).to.eql(pm.environment.get("course_id")); });']),
        _request("7. Update price", "PATCH", "/courses/{{course_id}}",
                 status_test(200) + ['pm.test("Price updated", function () { pm.expect(pm.response.json().price).to.eql(2999); });'],
                 body={"price": 2999}, auth=True),
        _request("8. Delete course", "DELETE", "/courses/{{course_id}}", status_test(204), auth=True),
        _request("9. Deleted course is gone", "GET", "/courses/{{course_id}}",
                 status_test(404) + ['pm.test("Fast response", function () { pm.expect(pm.response.responseTime).to.be.below(1000); });']),
    ]
    collection = {"info": {"name": "Upsynz Course API", "description": "Unit 5.18 classwork collection",
                            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"},
                  "item": items}
    environment = {"name": "Upsynz Local", "_postman_variable_scope": "environment",
                   "values": [{"key": "base_url", "value": "http://127.0.0.1:8000", "enabled": True},
                              {"key": "token", "value": "", "enabled": True},
                              {"key": "course_id", "value": "", "enabled": True}]}
    with open(os.path.join(folder, "Upsynz_Course_API.postman_collection.json"), "w") as f:
        json.dump(collection, f, indent=2)
    with open(os.path.join(folder, "Upsynz_Local.postman_environment.json"), "w") as f:
        json.dump(environment, f, indent=2)
    print("Wrote the Postman collection and environment files")


MODES = {"postman": write_postman_files}


# ============================================================================
# PART C (practice in Postman) — steps
#   1. Import both JSON files. Select the 'Upsynz Local' environment (top right).
#   2. Send '1. Login' — check the Tests tab passes and {{token}} is filled.
#   3. Send the other requests in order and read each test result.
#   4. Collection → Run: run all nine requests and confirm every test passes.
#   5. Command line (optional):  npm install -g newman
#      newman run Upsynz_Course_API.postman_collection.json -e Upsynz_Local.postman_environment.json
# ============================================================================

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What is a Postman collection?
# Answer: A saved, organised set of requests that can be shared and run
# together.
#
# Q2. What does {{base_url}} mean in a URL?
# Answer: A variable taken from the selected environment.
#
# Q3. How do you check a status code in a Postman test?
# Answer: pm.response.to.have.status(201) inside pm.test(…).
#
# Q4. How does the token reach later requests?
# Answer: The login test script saves it with pm.environment.set("token", …);
# requests use Bearer {{token}}.
#
# Q5. What does the Collection Runner do?
# Answer: Runs every request in the collection in order and reports passed and
# failed tests.
#
# ============================================================================
# SUMMARY
#   • Postman sends any HTTP request and saves it in collections.
#   • Environments hold variables like base_url and token.
#   • pm.test scripts check status codes and data automatically.
#   • The Collection Runner (or newman) tests the whole API in one go.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/token', {'data': {'username': 'asha@upsynz.com', 'password': 'admin12345'}}),
    ('GET', '/courses', {}),
    ('POST', '/courses', {'auth': True, 'json': {'title': 'FastAPI Essentials', 'level': 'intermediate', 'price': 3499}}),
    ('POST', '/courses', {'json': {'title': 'Should fail', 'price': 100}}),
    ('POST', '/courses', {'auth': True, 'json': {'title': 'No', 'price': -1}}),
    ('GET', '/courses/2', {}),
    ('PATCH', '/courses/2', {'auth': True, 'json': {'price': 2999}}),
    ('DELETE', '/courses/2', {'auth': True}),
    ('GET', '/courses/2', {}),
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
#   POST /token  ->  200
#       {"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhc2hhQHVwc3luei5jb20iLCJleHAiOjE3OTQzNjk4NjF9.R04JkxL8Qq-dQqTavxGHDKb0VpaAlCHyMj5HnuIHZMc","token_type":"bearer"}
#   GET /courses  ->  200
#       [{"id":1,"title":"Python Basics","level":"beginner","price":2999.0}]
#   POST /courses  ->  201
#       {"id":2,"title":"FastAPI Essentials","level":"intermediate","price":3499.0}
#   POST /courses  ->  401
#       {"detail":"Not authenticated"}
#   POST /courses  ->  422
#       {"detail":[{"type":"string_too_short","loc":["body","title"],"msg":"String should have at least 3 characters","input":"No","ctx":{"min_length":3}},{"type":"greater_than","loc":["body","price"],"msg":"Input should be greater than 0","input":-1,"ctx":{"gt":0.0}}]}
#   GET /courses/2  ->  200
#       {"id":2,"title":"FastAPI Essentials","level":"intermediate","price":3499.0}
#   PATCH /courses/2  ->  200
#       {"id":2,"title":"FastAPI Essentials","level":"intermediate","price":2999}
#   DELETE /courses/2  ->  204
#   GET /courses/2  ->  404
#       {"detail":"Course not found"}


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
