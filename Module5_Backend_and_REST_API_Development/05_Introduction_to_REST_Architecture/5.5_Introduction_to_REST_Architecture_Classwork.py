"""
Unit 5.5 — Introduction to REST Architecture
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Design resource-based URLs
  • Map HTTP methods to actions
  • Compare RPC-style and RESTful designs
  • Return paged JSON representations

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI, HTTPException, Response

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="REST Design Demo")

COURSES = {
    1: {"id": 1, "title": "Python Basics", "level": "beginner", "price": 2999},
    2: {"id": 2, "title": "SQL Basics", "level": "beginner", "price": 1999},
    3: {"id": 3, "title": "FastAPI Essentials", "level": "intermediate", "price": 3499},
    4: {"id": 4, "title": "Data Analysis", "level": "intermediate", "price": 3999},
    5: {"id": 5, "title": "Machine Learning", "level": "advanced", "price": 5999},
}
STUDENTS = {1: ["Asha", "Ravi"], 3: ["Divya"]}


# A1. NOT RESTful (RPC style): verbs in URLs, a new URL for every action.
@app.get("/rpc/getAllCourses", tags=["avoid this style"])
def rpc_get_all():
    return list(COURSES.values())


@app.post("/rpc/deleteCourse", tags=["avoid this style"])
def rpc_delete(id: int):
    return {"deleted": id}


# A2. RESTful: one URL per resource; the HTTP method says what to do.
#     Collections use plural nouns; filters and paging are query parameters.
@app.get("/v1/courses", tags=["courses"])
def list_courses(level: str | None = None, page: int = 1, size: int = 2):
    items = [c for c in COURSES.values() if level is None or c["level"] == level]
    start = (page - 1) * size
    return {"items": items[start:start + size], "total": len(items), "page": page, "size": size}


@app.get("/v1/courses/{course_id}", tags=["courses"])
def get_course(course_id: int):
    if course_id not in COURSES:
        raise HTTPException(404, "Course not found")
    return COURSES[course_id]


@app.delete("/v1/courses/{course_id}", tags=["courses"], status_code=204)
def delete_course(course_id: int):
    if course_id not in COURSES:
        raise HTTPException(404, "Course not found")
    del COURSES[course_id]
    return Response(status_code=204)


# A3. Nested resources express relationships: students OF a course.
@app.get("/v1/courses/{course_id}/students", tags=["courses"])
def course_students(course_id: int):
    if course_id not in COURSES:
        raise HTTPException(404, "Course not found")
    return STUDENTS.get(course_id, [])


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Rewrite '/rpc/getStudentsByCourse?courseId=3' in REST style.
#   Answer:  GET /v1/courses/3/students   (already implemented above)

# Exercise 2: Add sorting: GET /v1/courses?sort=price or sort=-price (descending).
@app.get("/v1/courses-sorted", tags=["courses"])
def sorted_courses(sort: str = "id"):
    key = sort.lstrip("-")
    if key not in {"id", "title", "price"}:
        raise HTTPException(400, "sort must be id, title or price (prefix - for descending)")
    return sorted(COURSES.values(), key=lambda c: c[key], reverse=sort.startswith("-"))


# Exercise 3: Design (as comments) the REST API for a library.
#   GET    /v1/books               list books (?author=&page=)
#   POST   /v1/books               add a book                 -> 201
#   GET    /v1/books/{id}          one book                   -> 200 / 404
#   PATCH  /v1/books/{id}          update some fields         -> 200
#   DELETE /v1/books/{id}          remove                     -> 204
#   GET    /v1/members/{id}/loans  loans of one member
#   POST   /v1/loans               borrow a book              -> 201

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What is a resource in REST?
# Answer: A thing the API exposes — a course, a student — identified by a URL.
#
# Q2. Where do verbs go in a RESTful API?
# Answer: In the HTTP method (GET, POST, …), not in the URL.
#
# Q3. How do you express 'students of course 3'?
# Answer: A nested URL: GET /courses/3/students.
#
# Q4. Why include total and page in list responses?
# Answer: So clients can build pagination.
#
# Q5. Name three REST constraints.
# Answer: Client–server, stateless, cacheable (also uniform interface, layered
# system).
#
# ============================================================================
# SUMMARY
#   • REST models an API as resources with URLs.
#   • HTTP methods express actions; URLs are plural nouns.
#   • Query parameters filter, sort and page.
#   • Lists can return paging metadata.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/rpc/getAllCourses', {}),
    ('GET', '/v1/courses', {}),
    ('GET', '/v1/courses', {'params': {'page': 2}}),
    ('GET', '/v1/courses', {'params': {'level': 'intermediate'}}),
    ('GET', '/v1/courses/3', {}),
    ('GET', '/v1/courses/3/students', {}),
    ('GET', '/v1/courses-sorted', {'params': {'sort': '-price'}}),
    ('GET', '/v1/courses-sorted', {'params': {'sort': 'colour'}}),
    ('DELETE', '/v1/courses/5', {}),
    ('GET', '/v1/courses/5', {}),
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
#   GET /rpc/getAllCourses  ->  200
#       [{"id":1,"title":"Python Basics","level":"beginner","price":2999},{"id":2,"title":"SQL Basics","level":"beginner","price":1999},{"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499},{"id":4,"title":"Data Analysis","level":"intermediate","price":3999},{"id":5,"title":"Machine Lear ...
#   GET /v1/courses  ->  200
#       {"items":[{"id":1,"title":"Python Basics","level":"beginner","price":2999},{"id":2,"title":"SQL Basics","level":"beginner","price":1999}],"total":5,"page":1,"size":2}
#   GET /v1/courses  ->  200
#       {"items":[{"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499},{"id":4,"title":"Data Analysis","level":"intermediate","price":3999}],"total":5,"page":2,"size":2}
#   GET /v1/courses  ->  200
#       {"items":[{"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499},{"id":4,"title":"Data Analysis","level":"intermediate","price":3999}],"total":2,"page":1,"size":2}
#   GET /v1/courses/3  ->  200
#       {"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499}
#   GET /v1/courses/3/students  ->  200
#       ["Divya"]
#   GET /v1/courses-sorted  ->  200
#       [{"id":5,"title":"Machine Learning","level":"advanced","price":5999},{"id":4,"title":"Data Analysis","level":"intermediate","price":3999},{"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499},{"id":1,"title":"Python Basics","level":"beginner","price":2999},{"id":2,"title":"SQL Ba ...
#   GET /v1/courses-sorted  ->  400
#       {"detail":"sort must be id, title or price (prefix - for descending)"}
#   DELETE /v1/courses/5  ->  204
#   GET /v1/courses/5  ->  404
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
