"""
Unit 5.11 — HTTP Methods and Status Codes
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Use get, post, put, patch and delete decorators
  • Return 201 and 204 where appropriate
  • Raise 400, 404 and 409 with HTTPException
  • Implement PUT and PATCH correctly

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from datetime import date

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Methods & Status Codes Demo")


class CourseIn(BaseModel):
    title: str = Field(min_length=3)
    price: float = Field(gt=0)
    start: date
    end: date


class CoursePatch(BaseModel):
    title: str | None = None
    price: float | None = Field(default=None, gt=0)


DB: dict[int, dict] = {}


def find_or_404(course_id: int) -> dict:
    if course_id not in DB:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Course not found")
    return DB[course_id]


# A1. POST -> 201 Created. 409 for duplicates, 400 for impossible data.
@app.post("/courses", status_code=status.HTTP_201_CREATED)
def create(course: CourseIn):
    if any(c["title"].lower() == course.title.lower() for c in DB.values()):
        raise HTTPException(status.HTTP_409_CONFLICT, "A course with this title already exists")
    if course.end <= course.start:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "end must be after start")
    new_id = max(DB, default=0) + 1
    DB[new_id] = {"id": new_id, **course.model_dump(mode="json")}
    return DB[new_id]


# A2. GET -> 200 OK (or 404).
@app.get("/courses/{course_id}")
def read(course_id: int):
    return find_or_404(course_id)


# A3. PUT replaces EVERYTHING (all fields required).
@app.put("/courses/{course_id}")
def replace(course_id: int, course: CourseIn):
    find_or_404(course_id)
    DB[course_id] = {"id": course_id, **course.model_dump(mode="json")}
    return DB[course_id]


# A4. PATCH changes only the fields sent.
@app.patch("/courses/{course_id}")
def patch(course_id: int, changes: CoursePatch):
    course = find_or_404(course_id)
    course.update(changes.model_dump(exclude_unset=True))
    return course


# A5. DELETE -> 204 No Content (empty body).
@app.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(course_id: int):
    find_or_404(course_id)
    del DB[course_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: 401 vs 403 — a fake admin-only route using a header.
@app.post("/courses/{course_id}/publish")
def publish(course_id: int, x_role: str | None = None):
    if x_role is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Please log in")
    if x_role != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Only admins can publish")
    find_or_404(course_id)["published"] = True
    return {"published": course_id}


# Exercise 2: Return 200 with the remaining count after a delete instead of 204.
@app.delete("/courses-with-count/{course_id}")
def delete_with_count(course_id: int):
    find_or_404(course_id)
    del DB[course_id]
    return {"deleted": course_id, "remaining": len(DB)}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Which code should a successful POST return?
# Answer: 201 Created.
#
# Q2. Which code means 'logged in but not allowed'?
# Answer: 403 Forbidden.
#
# Q3. What is the difference between PUT and PATCH?
# Answer: PUT replaces the whole resource (all fields required); PATCH changes
# only the fields sent.
#
# Q4. Which code for a duplicate title?
# Answer: 409 Conflict.
#
# Q5. What does a 204 response contain?
# Answer: No body at all.
#
# ============================================================================
# SUMMARY
#   • One decorator per HTTP method.
#   • 201 for create, 204 for delete, 200 for the rest.
#   • Raise HTTPException with 400, 401, 403, 404 or 409 as appropriate.
#   • PUT replaces; PATCH updates partially.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/courses', {'json': {'title': 'Python Basics', 'price': 2999, 'start': '2026-07-01', 'end': '2026-08-01'}}),
    ('POST', '/courses', {'json': {'title': 'python basics', 'price': 2999, 'start': '2026-07-01', 'end': '2026-08-01'}}),
    ('POST', '/courses', {'json': {'title': 'SQL Basics', 'price': 1999, 'start': '2026-07-10', 'end': '2026-07-01'}}),
    ('POST', '/courses', {'json': {'title': 'SQL Basics', 'price': 1999, 'start': '2026-07-10', 'end': '2026-08-10'}}),
    ('GET', '/courses/1', {}),
    ('GET', '/courses/42', {}),
    ('PATCH', '/courses/1', {'json': {'price': 2499}}),
    ('PUT', '/courses/1', {'json': {'title': 'Python Pro', 'price': 3999, 'start': '2026-07-01', 'end': '2026-09-01'}}),
    ('PUT', '/courses/1', {'json': {'title': 'Python Pro'}}),
    ('POST', '/courses/1/publish', {}),
    ('POST', '/courses/1/publish', {'params': {'x_role': 'student'}}),
    ('POST', '/courses/1/publish', {'params': {'x_role': 'admin'}}),
    ('DELETE', '/courses/2', {}),
    ('DELETE', '/courses/2', {}),
    ('DELETE', '/courses-with-count/1', {}),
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
#   POST /courses  ->  201
#       {"id":1,"title":"Python Basics","price":2999.0,"start":"2026-07-01","end":"2026-08-01"}
#   POST /courses  ->  409
#       {"detail":"A course with this title already exists"}
#   POST /courses  ->  400
#       {"detail":"end must be after start"}
#   POST /courses  ->  201
#       {"id":2,"title":"SQL Basics","price":1999.0,"start":"2026-07-10","end":"2026-08-10"}
#   GET /courses/1  ->  200
#       {"id":1,"title":"Python Basics","price":2999.0,"start":"2026-07-01","end":"2026-08-01"}
#   GET /courses/42  ->  404
#       {"detail":"Course not found"}
#   PATCH /courses/1  ->  200
#       {"id":1,"title":"Python Basics","price":2499.0,"start":"2026-07-01","end":"2026-08-01"}
#   PUT /courses/1  ->  200
#       {"id":1,"title":"Python Pro","price":3999.0,"start":"2026-07-01","end":"2026-09-01"}
#   PUT /courses/1  ->  422
#       {"detail":[{"type":"missing","loc":["body","price"],"msg":"Field required","input":{"title":"Python Pro"}},{"type":"missing","loc":["body","start"],"msg":"Field required","input":{"title":"Python Pro"}},{"type":"missing","loc":["body","end"],"msg":"Field required","input":{"title":"Python Pro"}}]}
#   POST /courses/1/publish  ->  401
#       {"detail":"Please log in"}
#   POST /courses/1/publish  ->  403
#       {"detail":"Only admins can publish"}
#   POST /courses/1/publish  ->  200
#       {"published":1}
#   DELETE /courses/2  ->  204
#   DELETE /courses/2  ->  404
#       {"detail":"Course not found"}
#   DELETE /courses-with-count/1  ->  200
#       {"deleted":1,"remaining":0}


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
