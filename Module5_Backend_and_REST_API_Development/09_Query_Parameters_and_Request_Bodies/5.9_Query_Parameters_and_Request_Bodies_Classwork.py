"""
Unit 5.9 — Query Parameters and Request Bodies
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Use optional and required query parameters
  • Validate and page with Query()
  • Receive JSON request bodies with Pydantic
  • Combine path, query and body parameters

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Query & Body Demo")

COURSES = [
    {"id": 1, "title": "Python Basics", "level": "beginner", "price": 2999, "tags": ["python"]},
    {"id": 2, "title": "SQL Basics", "level": "beginner", "price": 1999, "tags": ["sql"]},
    {"id": 3, "title": "FastAPI Essentials", "level": "intermediate", "price": 3499, "tags": ["python", "api"]},
    {"id": 4, "title": "Data Analysis with Pandas", "level": "intermediate", "price": 3999, "tags": ["python", "data"]},
    {"id": 5, "title": "Machine Learning", "level": "advanced", "price": 5999, "tags": ["python", "ml"]},
]


# A1. Query parameters: arguments NOT in the path. A default makes them optional.
#     Query() adds validation rules (shown in /docs).
@app.get("/courses")
def list_courses(
    level: str | None = None,
    q: Annotated[str | None, Query(max_length=50)] = None,
    max_price: Annotated[float | None, Query(gt=0)] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
):
    items = COURSES
    if level:
        items = [c for c in items if c["level"] == level]
    if q:
        items = [c for c in items if q.lower() in c["title"].lower()]
    if max_price:
        items = [c for c in items if c["price"] <= max_price]
    return {"total": len(items), "items": items[skip: skip + limit]}


# A2. A REQUIRED query parameter (no default).
@app.get("/search")
def search(q: Annotated[str, Query(min_length=2)]):
    return [c["title"] for c in COURSES if q.lower() in c["title"].lower()]


# A3. A list in the query string: ?tag=python&tag=api
@app.get("/courses/by-tags")
def by_tags(tag: Annotated[list[str], Query()] = []):
    return [c["title"] for c in COURSES if all(t in c["tags"] for t in tag)]


# A4. Request body: a Pydantic model parameter is read from the JSON body.
class CourseIn(BaseModel):
    title: str
    level: str = "beginner"
    price: float
    tags: list[str] = []


@app.post("/courses", status_code=201)
def create_course(course: CourseIn):
    new = {"id": max(c["id"] for c in COURSES) + 1, **course.model_dump()}
    COURSES.append(new)
    return new


# A5. Path + query + body in one endpoint.
@app.put("/courses/{course_id}")
def replace_course(course_id: int, course: CourseIn, notify: bool = False):
    for i, c in enumerate(COURSES):
        if c["id"] == course_id:
            COURSES[i] = {"id": course_id, **course.model_dump()}
            return {"updated": COURSES[i], "notified_students": notify}
    raise HTTPException(404, "Course not found")


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: GET /courses/cheapest?n=3 — the n cheapest courses (1 <= n <= 10).
@app.get("/courses/cheapest")
def cheapest(n: Annotated[int, Query(ge=1, le=10)] = 3):
    return sorted(COURSES, key=lambda c: c["price"])[:n]


# Exercise 2: POST /feedback with a body (course_id, rating, comment optional).
class FeedbackIn(BaseModel):
    course_id: int
    rating: int
    comment: str | None = None


@app.post("/feedback", status_code=201)
def give_feedback(fb: FeedbackIn):
    return {"thanks": True, "feedback": fb.model_dump()}


# Exercise 3: GET /price-range?min_price=&max_price= with a 400 if min > max.
@app.get("/price-range")
def price_range(min_price: float = 0, max_price: float = 10_000):
    if min_price > max_price:
        raise HTTPException(400, "min_price must not be greater than max_price")
    return [c["title"] for c in COURSES if min_price <= c["price"] <= max_price]

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. How does FastAPI decide a parameter is a query parameter?
# Answer: It is a simple type (int, str, …) that does not appear in the path.
#
# Q2. How do you make a query parameter optional?
# Answer: Give it a default value, e.g. level: str | None = None.
#
# Q3. What does Query(ge=1, le=50) do?
# Answer: Rejects values outside 1–50 with a 422 error.
#
# Q4. Where is a Pydantic model parameter read from?
# Answer: The JSON request body.
#
# Q5. How do you accept ?tag=a&tag=b as a list?
# Answer: Annotated[list[str], Query()].
#
# ============================================================================
# SUMMARY
#   • Path identifies, query filters, body carries data.
#   • Defaults make query parameters optional.
#   • Query() validates lengths and ranges.
#   • Pydantic models read JSON bodies.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/courses', {'params': {'level': 'beginner'}}),
    ('GET', '/courses', {'params': {'q': 'python', 'max_price': 3500}}),
    ('GET', '/courses', {'params': {'skip': 3, 'limit': 1}}),
    ('GET', '/courses', {'params': {'limit': 500}}),
    ('GET', '/search', {}),
    ('GET', '/search', {'params': {'q': 'basics'}}),
    ('GET', '/courses/by-tags', {'params': [('tag', 'python'), ('tag', 'api')]}),
    ('POST', '/courses', {'json': {'title': 'Docker Basics', 'price': 2499, 'tags': ['devops']}}),
    ('POST', '/courses', {'json': {'title': 'No price'}}),
    ('PUT', '/courses/2', {'params': {'notify': 'true'}, 'json': {'title': 'SQL Mastery', 'price': 2999}}),
    ('GET', '/courses/cheapest', {'params': {'n': 2}}),
    ('POST', '/feedback', {'json': {'course_id': 1, 'rating': 5}}),
    ('GET', '/price-range', {'params': {'min_price': 5000, 'max_price': 1000}}),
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
#       {"total":2,"items":[{"id":1,"title":"Python Basics","level":"beginner","price":2999,"tags":["python"]},{"id":2,"title":"SQL Basics","level":"beginner","price":1999,"tags":["sql"]}]}
#   GET /courses  ->  200
#       {"total":1,"items":[{"id":1,"title":"Python Basics","level":"beginner","price":2999,"tags":["python"]}]}
#   GET /courses  ->  200
#       {"total":5,"items":[{"id":4,"title":"Data Analysis with Pandas","level":"intermediate","price":3999,"tags":["python","data"]}]}
#   GET /courses  ->  422
#       {"detail":[{"type":"less_than_equal","loc":["query","limit"],"msg":"Input should be less than or equal to 50","input":"500","ctx":{"le":50}}]}
#   GET /search  ->  422
#       {"detail":[{"type":"missing","loc":["query","q"],"msg":"Field required","input":null}]}
#   GET /search  ->  200
#       ["Python Basics","SQL Basics"]
#   GET /courses/by-tags  ->  200
#       ["FastAPI Essentials"]
#   POST /courses  ->  201
#       {"id":6,"title":"Docker Basics","level":"beginner","price":2499.0,"tags":["devops"]}
#   POST /courses  ->  422
#       {"detail":[{"type":"missing","loc":["body","price"],"msg":"Field required","input":{"title":"No price"}}]}
#   PUT /courses/2  ->  200
#       {"updated":{"id":2,"title":"SQL Mastery","level":"beginner","price":2999.0,"tags":[]},"notified_students":true}
#   GET /courses/cheapest  ->  200
#       [{"id":6,"title":"Docker Basics","level":"beginner","price":2499.0,"tags":["devops"]},{"id":1,"title":"Python Basics","level":"beginner","price":2999,"tags":["python"]}]
#   POST /feedback  ->  201
#       {"thanks":true,"feedback":{"course_id":1,"rating":5,"comment":null}}
#   GET /price-range  ->  400
#       {"detail":"min_price must not be greater than max_price"}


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
