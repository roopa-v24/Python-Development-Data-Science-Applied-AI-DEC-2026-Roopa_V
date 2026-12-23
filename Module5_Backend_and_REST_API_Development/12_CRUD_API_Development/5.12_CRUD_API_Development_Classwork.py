"""
Unit 5.12 — CRUD API Development
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Build all five CRUD endpoints for a resource
  • Use Create, Update and Out schemas with response_model
  • Add filtering, paging and duplicate checks
  • Test the full CRUD cycle

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

# ============================================================================
# PART A — GUIDED EXAMPLES: a complete CRUD API for courses
# ============================================================================

app = FastAPI(title="Course Catalogue API — CRUD")


class CourseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=80)
    level: str = "beginner"
    price: float = Field(gt=0)


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=80)
    level: str | None = None
    price: float | None = Field(default=None, gt=0)


class CourseOut(CourseCreate):
    id: int


DB: dict[int, CourseOut] = {}      # in-memory "database" (lost on restart)
next_id = 1


# CREATE
@app.post("/courses", response_model=CourseOut, status_code=status.HTTP_201_CREATED)
def create_course(data: CourseCreate):
    global next_id
    if any(c.title.lower() == data.title.lower() for c in DB.values()):
        raise HTTPException(status.HTTP_409_CONFLICT, "Course title already exists")
    course = CourseOut(id=next_id, **data.model_dump())
    DB[next_id] = course
    next_id += 1
    return course


# READ (list, with filtering and paging)
@app.get("/courses", response_model=list[CourseOut])
def list_courses(level: str | None = None, skip: int = 0, limit: int = 10):
    items = [c for c in DB.values() if level is None or c.level == level]
    return items[skip: skip + limit]


# READ (one)
@app.get("/courses/{course_id}", response_model=CourseOut)
def get_course(course_id: int):
    if course_id not in DB:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Course not found")
    return DB[course_id]


# UPDATE (partial)
@app.patch("/courses/{course_id}", response_model=CourseOut)
def update_course(course_id: int, changes: CourseUpdate):
    course = get_course(course_id)                     # reuse the 404 check
    DB[course_id] = course.model_copy(update=changes.model_dump(exclude_unset=True))
    return DB[course_id]


# DELETE
@app.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int):
    get_course(course_id)
    del DB[course_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: PUT /courses/{id} — full replacement.
@app.put("/courses/{course_id}", response_model=CourseOut)
def replace_course(course_id: int, data: CourseCreate):
    get_course(course_id)
    DB[course_id] = CourseOut(id=course_id, **data.model_dump())
    return DB[course_id]


# Exercise 2: GET /courses-stats — count per level and average price.
@app.get("/courses-stats")
def course_stats():
    levels: dict[str, int] = {}
    for c in DB.values():
        levels[c.level] = levels.get(c.level, 0) + 1
    avg = round(sum(c.price for c in DB.values()) / len(DB), 2) if DB else 0
    return {"total": len(DB), "per_level": levels, "average_price": avg}


# Exercise 3: Bulk create — POST /courses/bulk with a list body.
@app.post("/courses/bulk", response_model=list[CourseOut], status_code=201)
def bulk_create(items: list[CourseCreate]):
    return [create_course(item) for item in items]

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Name the five CRUD endpoints for courses.
# Answer: POST /courses, GET /courses, GET /courses/{id}, PATCH (or PUT)
# /courses/{id}, DELETE /courses/{id}.
#
# Q2. What does response_model=CourseOut do?
# Answer: Validates and filters the returned data to the CourseOut shape and
# documents it.
#
# Q3. Why reuse get_course() inside update and delete?
# Answer: One place performs the 404 check — less duplicated code.
#
# Q4. What happens to the in-memory data when the server restarts?
# Answer: It is lost — that is why we move to PostgreSQL next.
#
# Q5. Which code does a duplicate title return?
# Answer: 409 Conflict.
#
# ============================================================================
# SUMMARY
#   • CRUD = POST, GET list, GET one, PATCH/PUT, DELETE.
#   • Schemas: Create for input, Update for patches, Out for responses.
#   • Reuse a find-or-404 helper.
#   • In-memory storage is only for learning.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/courses', {'json': {'title': 'Python Basics', 'price': 2999}}),
    ('POST', '/courses', {'json': {'title': 'FastAPI Essentials', 'level': 'intermediate', 'price': 3499}}),
    ('POST', '/courses', {'json': {'title': 'python basics', 'price': 100}}),
    ('POST', '/courses/bulk', {'json': [{'title': 'SQL Basics', 'price': 1999}, {'title': 'ML Intro', 'level': 'advanced', 'price': 5999}]}),
    ('GET', '/courses', {}),
    ('GET', '/courses', {'params': {'level': 'beginner'}}),
    ('GET', '/courses/2', {}),
    ('GET', '/courses/99', {}),
    ('PATCH', '/courses/1', {'json': {'price': 2499}}),
    ('PUT', '/courses/4', {'json': {'title': 'Machine Learning', 'level': 'advanced', 'price': 6499}}),
    ('DELETE', '/courses/3', {}),
    ('GET', '/courses/3', {}),
    ('GET', '/courses-stats', {}),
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
#       {"title":"Python Basics","level":"beginner","price":2999.0,"id":1}
#   POST /courses  ->  201
#       {"title":"FastAPI Essentials","level":"intermediate","price":3499.0,"id":2}
#   POST /courses  ->  409
#       {"detail":"Course title already exists"}
#   POST /courses/bulk  ->  201
#       [{"title":"SQL Basics","level":"beginner","price":1999.0,"id":3},{"title":"ML Intro","level":"advanced","price":5999.0,"id":4}]
#   GET /courses  ->  200
#       [{"title":"Python Basics","level":"beginner","price":2999.0,"id":1},{"title":"FastAPI Essentials","level":"intermediate","price":3499.0,"id":2},{"title":"SQL Basics","level":"beginner","price":1999.0,"id":3},{"title":"ML Intro","level":"advanced","price":5999.0,"id":4}]
#   GET /courses  ->  200
#       [{"title":"Python Basics","level":"beginner","price":2999.0,"id":1},{"title":"SQL Basics","level":"beginner","price":1999.0,"id":3}]
#   GET /courses/2  ->  200
#       {"title":"FastAPI Essentials","level":"intermediate","price":3499.0,"id":2}
#   GET /courses/99  ->  404
#       {"detail":"Course not found"}
#   PATCH /courses/1  ->  200
#       {"title":"Python Basics","level":"beginner","price":2499.0,"id":1}
#   PUT /courses/4  ->  200
#       {"title":"Machine Learning","level":"advanced","price":6499.0,"id":4}
#   DELETE /courses/3  ->  204
#   GET /courses/3  ->  404
#       {"detail":"Course not found"}
#   GET /courses-stats  ->  200
#       {"total":3,"per_level":{"beginner":1,"intermediate":1,"advanced":1},"average_price":4165.67}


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
