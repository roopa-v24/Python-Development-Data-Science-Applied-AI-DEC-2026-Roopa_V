"""
Unit 5.8 — Routing and Path Parameters
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Declare path parameters with types
  • Return 404 with HTTPException
  • Validate path values with Path() and Enum
  • Order routes correctly and group them with APIRouter

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from enum import Enum
from typing import Annotated

from fastapi import APIRouter, FastAPI, HTTPException, Path

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Routing Demo")

COURSES = {
    1: {"id": 1, "title": "Python Basics", "level": "beginner", "lessons": ["Intro", "Variables", "Loops"]},
    2: {"id": 2, "title": "SQL Basics", "level": "beginner", "lessons": ["SELECT", "WHERE"]},
    3: {"id": 3, "title": "FastAPI Essentials", "level": "intermediate", "lessons": ["Routes", "Models"]},
}


# A1. Route order matters: the FIXED path /courses/latest must come BEFORE
#     the variable path /courses/{course_id}, or "latest" would be parsed as an id.
@app.get("/courses/latest")
def latest_course():
    return COURSES[max(COURSES)]


# A2. A typed path parameter. "3" in the URL arrives as the int 3; "abc" -> 422.
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    if course_id not in COURSES:
        raise HTTPException(status_code=404, detail="Course not found")
    return COURSES[course_id]


# A3. Several path parameters, and validation with Path(): lesson_no must be >= 1.
@app.get("/courses/{course_id}/lessons/{lesson_no}")
def get_lesson(course_id: int, lesson_no: Annotated[int, Path(ge=1, description="1 = first lesson")]):
    course = get_course(course_id)
    if lesson_no > len(course["lessons"]):
        raise HTTPException(404, "Lesson not found")
    return {"course": course["title"], "lesson_no": lesson_no, "title": course["lessons"][lesson_no - 1]}


# A4. Enum path parameters accept only fixed values (and /docs shows a dropdown).
class Level(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"


@app.get("/levels/{level}")
def courses_by_level(level: Level):
    return [c["title"] for c in COURSES.values() if c["level"] == level.value]


# A5. APIRouter groups related routes under a prefix (more in Unit 5.20).
mentors = APIRouter(prefix="/mentors", tags=["mentors"])
MENTORS = {"asha": {"name": "Asha", "subject": "Python"}, "ravi": {"name": "Ravi", "subject": "SQL"}}


@mentors.get("/{username}")
def get_mentor(username: str):
    if username not in MENTORS:
        raise HTTPException(404, "Mentor not found")
    return MENTORS[username]


app.include_router(mentors)


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: GET /students/{roll_no} where roll_no is a STRING like "R001".
STUDENTS = {"R001": "Divya", "R002": "Kavin"}


@app.get("/students/{roll_no}")
def get_student(roll_no: str):
    if roll_no not in STUDENTS:
        raise HTTPException(404, "Student not found")
    return {"roll_no": roll_no, "name": STUDENTS[roll_no]}


# Exercise 2: Restrict an id to 1–9999 with Path(ge=1, le=9999).
@app.get("/orders/{order_id}")
def get_order(order_id: Annotated[int, Path(ge=1, le=9999)]):
    return {"order_id": order_id, "status": "shipped"}


# Exercise 3: A path parameter that contains slashes, using the :path converter.
@app.get("/files/{file_path:path}")
def read_file_path(file_path: str):
    return {"requested": file_path, "parts": file_path.split("/")}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. How is a path parameter written in a route?
# Answer: In braces, e.g. /courses/{course_id}, with a matching function
# argument.
#
# Q2. What happens when /courses/abc is called and course_id is an int?
# Answer: FastAPI returns 422 — the value can't be converted.
#
# Q3. Why must /courses/latest be declared before /courses/{course_id}?
# Answer: Routes are matched in order; the variable route would capture
# 'latest' first.
#
# Q4. What does Path(ge=1) do?
# Answer: Rejects values below 1 with a 422 error and documents the rule.
#
# Q5. What is APIRouter for?
# Answer: Grouping related routes with a shared prefix and tags, then
# including them in the app.
#
# ============================================================================
# SUMMARY
#   • Path parameters are declared in braces and typed in the function.
#   • Types convert and validate automatically.
#   • Raise HTTPException(404) for missing resources.
#   • Use Path(), Enum, route order and APIRouter for clean routing.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/courses/2', {}),
    ('GET', '/courses/99', {}),
    ('GET', '/courses/abc', {}),
    ('GET', '/courses/latest', {}),
    ('GET', '/courses/1/lessons/2', {}),
    ('GET', '/courses/1/lessons/0', {}),
    ('GET', '/levels/beginner', {}),
    ('GET', '/levels/expert', {}),
    ('GET', '/mentors/asha', {}),
    ('GET', '/students/R002', {}),
    ('GET', '/orders/10000', {}),
    ('GET', '/files/notes/week5/day1.pdf', {}),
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
#   GET /courses/2  ->  200
#       {"id":2,"title":"SQL Basics","level":"beginner","lessons":["SELECT","WHERE"]}
#   GET /courses/99  ->  404
#       {"detail":"Course not found"}
#   GET /courses/abc  ->  422
#       {"detail":[{"type":"int_parsing","loc":["path","course_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}
#   GET /courses/latest  ->  200
#       {"id":3,"title":"FastAPI Essentials","level":"intermediate","lessons":["Routes","Models"]}
#   GET /courses/1/lessons/2  ->  200
#       {"course":"Python Basics","lesson_no":2,"title":"Variables"}
#   GET /courses/1/lessons/0  ->  422
#       {"detail":[{"type":"greater_than_equal","loc":["path","lesson_no"],"msg":"Input should be greater than or equal to 1","input":"0","ctx":{"ge":1}}]}
#   GET /levels/beginner  ->  200
#       ["Python Basics","SQL Basics"]
#   GET /levels/expert  ->  422
#       {"detail":[{"type":"enum","loc":["path","level"],"msg":"Input should be 'beginner', 'intermediate' or 'advanced'","input":"expert","ctx":{"expected":"'beginner', 'intermediate' or 'advanced'"}}]}
#   GET /mentors/asha  ->  200
#       {"name":"Asha","subject":"Python"}
#   GET /students/R002  ->  200
#       {"roll_no":"R002","name":"Kavin"}
#   GET /orders/10000  ->  422
#       {"detail":[{"type":"less_than_equal","loc":["path","order_id"],"msg":"Input should be less than or equal to 9999","input":"10000","ctx":{"le":9999}}]}
#   GET /files/notes/week5/day1.pdf  ->  200
#       {"requested":"notes/week5/day1.pdf","parts":["notes","week5","day1.pdf"]}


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
