"""
Unit 5.19 — Error Handling and Response Models
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Filter output with response models
  • Return paged envelopes and drop empty fields
  • Create custom exceptions with handlers
  • Give every error one consistent, safe format

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" email-validator
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Errors & Response Models")
logger = logging.getLogger("course_api")


# A1. Response models keep secrets inside: UserCreate has a password, UserOut doesn't.
class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str = Field(min_length=8)


class UserOut(BaseModel):
    id: int
    email: EmailStr
    name: str
    city: str | None = None


USERS: dict[int, dict] = {}


@app.post("/users", response_model=UserOut, status_code=201)
def register(user: UserCreate):
    if any(u["email"] == user.email for u in USERS.values()):
        raise HTTPException(409, "Email already registered")
    record = {"id": len(USERS) + 1, **user.model_dump(), "hashed_password": "argon2…", "is_admin": False}
    USERS[record["id"]] = record
    return record                        # password, hash and is_admin are filtered out


@app.get("/users/{user_id}", response_model=UserOut, response_model_exclude_none=True)
def get_user(user_id: int):
    if user_id not in USERS:
        raise HTTPException(404, "User not found")
    return USERS[user_id]                # city is None -> left out of the JSON


# A2. A paged envelope as a response model.
class Page(BaseModel):
    items: list[UserOut]
    total: int
    page: int
    size: int


@app.get("/users", response_model=Page)
def list_users(page: int = 1, size: int = 10):
    items = list(USERS.values())
    return {"items": items[(page - 1) * size: page * size], "total": len(items), "page": page, "size": size}


# A3. One error format for everything:  {"error": {"code": ..., "message": ...}}
def error_response(status: int, code: str, message: str, **extra) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message, **extra}})


CODES = {400: "BAD_REQUEST", 401: "NOT_AUTHENTICATED", 403: "FORBIDDEN", 404: "NOT_FOUND", 409: "CONFLICT"}


@app.exception_handler(StarletteHTTPException)
def http_error_handler(request: Request, exc: StarletteHTTPException):
    return error_response(exc.status_code, CODES.get(exc.status_code, "HTTP_ERROR"), str(exc.detail))


# A4. Friendlier validation errors (still 422).
@app.exception_handler(RequestValidationError)
def validation_handler(request: Request, exc: RequestValidationError):
    fields = [{"field": ".".join(str(p) for p in err["loc"][1:]), "message": err["msg"]} for err in exc.errors()]
    return error_response(422, "VALIDATION_ERROR", "Some fields are invalid", fields=fields)


# A5. Custom business exceptions keep HTTP details out of business code.
class CourseFullError(Exception):
    def __init__(self, course_id: int):
        self.course_id = course_id


@app.exception_handler(CourseFullError)
def course_full_handler(request: Request, exc: CourseFullError):
    return error_response(409, "COURSE_FULL", f"Course {exc.course_id} has no seats left")


SEATS = {1: 0, 2: 5}


@app.post("/courses/{course_id}/enroll")
def enroll(course_id: int):
    if course_id not in SEATS:
        raise HTTPException(404, "Course not found")
    if SEATS[course_id] == 0:
        raise CourseFullError(course_id)
    SEATS[course_id] -= 1
    return {"enrolled": True, "seats_left": SEATS[course_id]}


# A6. Unexpected errors: log details on the server, return a safe 500.
@app.exception_handler(Exception)
def unexpected_handler(request: Request, exc: Exception):
    logger.error("Unhandled error on %s %s", request.method, request.url.path, exc_info=exc)
    return error_response(500, "INTERNAL_ERROR", "Something went wrong. Please try again.")


@app.get("/buggy")
def buggy():
    return {"result": 1 / 0}           # a deliberate bug


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: A custom PaymentRequiredError -> 402 with code PAYMENT_REQUIRED.
class PaymentRequiredError(Exception):
    pass


@app.exception_handler(PaymentRequiredError)
def payment_handler(request: Request, exc: PaymentRequiredError):
    return error_response(402, "PAYMENT_REQUIRED", "Please complete payment to access this course")


@app.get("/courses/{course_id}/videos")
def videos(course_id: int, paid: bool = False):
    if not paid:
        raise PaymentRequiredError()
    return ["intro.mp4", "lesson1.mp4"]


# Exercise 2: Request a field that would expose the hash — response_model stops it.
@app.get("/users/{user_id}/raw", response_model=UserOut)
def raw_user(user_id: int):
    return get_user(user_id)

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What does response_model do to extra fields like hashed_password?
# Answer: Filters them out of the response.
#
# Q2. What does response_model_exclude_none=True do?
# Answer: Leaves fields whose value is None out of the JSON.
#
# Q3. Why use custom exception classes?
# Answer: Business code raises meaningful errors; one handler turns them into
# HTTP responses.
#
# Q4. Which exception does FastAPI raise for invalid input?
# Answer: RequestValidationError (returned as 422).
#
# Q5. What should a 500 response contain?
# Answer: A short, safe message — details go to the server logs, never to the
# client.
#
# ============================================================================
# SUMMARY
#   • Response models filter output and keep secrets in.
#   • Use paged envelopes and exclude_none where helpful.
#   • Custom exceptions + handlers express business rules.
#   • One consistent error format; safe 500s with server-side logging.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/users', {'json': {'email': 'asha@upsynz.com', 'name': 'Asha', 'password': 'supersecret'}}),
    ('POST', '/users', {'json': {'email': 'asha@upsynz.com', 'name': 'Asha', 'password': 'supersecret'}}),
    ('POST', '/users', {'json': {'email': 'not-an-email', 'name': 'Ravi', 'password': 'short'}}),
    ('GET', '/users/1', {}),
    ('GET', '/users/9', {}),
    ('GET', '/users', {}),
    ('POST', '/courses/2/enroll', {}),
    ('POST', '/courses/1/enroll', {}),
    ('POST', '/courses/7/enroll', {}),
    ('GET', '/buggy', {}),
    ('GET', '/courses/2/videos', {}),
    ('GET', '/courses/2/videos', {'params': {'paid': 'true'}}),
    ('GET', '/users/1/raw', {}),
    ('GET', '/no-such-route', {}),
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
#   POST /users  ->  201
#       {"id":1,"email":"asha@upsynz.com","name":"Asha","city":null}
#   POST /users  ->  409
#       {"error":{"code":"CONFLICT","message":"Email already registered"}}
#   POST /users  ->  422
#       {"error":{"code":"VALIDATION_ERROR","message":"Some fields are invalid","fields":[{"field":"email","message":"value is not a valid email address: An email address must have an @-sign."},{"field":"password","message":"String should have at least 8 characters"}]}}
#   GET /users/1  ->  200
#       {"id":1,"email":"asha@upsynz.com","name":"Asha"}
#   GET /users/9  ->  404
#       {"error":{"code":"NOT_FOUND","message":"User not found"}}
#   GET /users  ->  200
#       {"items":[{"id":1,"email":"asha@upsynz.com","name":"Asha","city":null}],"total":1,"page":1,"size":10}
#   POST /courses/2/enroll  ->  200
#       {"enrolled":true,"seats_left":4}
#   POST /courses/1/enroll  ->  409
#       {"error":{"code":"COURSE_FULL","message":"Course 1 has no seats left"}}
#   POST /courses/7/enroll  ->  404
#       {"error":{"code":"NOT_FOUND","message":"Course not found"}}
#   GET /buggy  ->  500
#       {"error":{"code":"INTERNAL_ERROR","message":"Something went wrong. Please try again."}}
#   GET /courses/2/videos  ->  402
#       {"error":{"code":"PAYMENT_REQUIRED","message":"Please complete payment to access this course"}}
#   GET /courses/2/videos  ->  200
#       ["intro.mp4","lesson1.mp4"]
#   GET /users/1/raw  ->  200
#       {"id":1,"email":"asha@upsynz.com","name":"Asha","city":null}
#   GET /no-such-route  ->  404
#       {"error":{"code":"NOT_FOUND","message":"Not Found"}}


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
