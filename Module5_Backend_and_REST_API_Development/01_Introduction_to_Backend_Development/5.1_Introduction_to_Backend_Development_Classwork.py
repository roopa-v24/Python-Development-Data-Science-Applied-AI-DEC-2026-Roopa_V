"""
Unit 5.1 — Introduction to Backend Development
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • See what a backend does: data, business rules and APIs
  • Return JSON from endpoints
  • Enforce business rules on the server
  • Recognise backend responsibilities in a working app

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI, HTTPException

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

# A1. A backend is a program running on a server that answers requests.
#     'app' is our backend application.
app = FastAPI(title="Upsynz Mini Backend")

# A2. The backend owns the data. (In real systems this lives in PostgreSQL —
#     Units 5.13–5.14. Here a dictionary keeps things simple.)
COURSES = {
    1: {"id": 1, "title": "Python Basics", "price": 2999, "seats": 2},
    2: {"id": 2, "title": "SQL Basics", "price": 1999, "seats": 0},
}
ENROLLMENTS: list[dict] = []


@app.get("/")
def home():
    return {"message": "Backend is running", "endpoints": ["/courses", "/docs"]}


@app.get("/courses")
def list_courses():
    # Returning Python lists/dicts -> FastAPI sends JSON
    return list(COURSES.values())


# A3. Business rules belong on the backend — the app or website can't be trusted
#     to enforce them. Enrolling checks: course exists, seats left, not a duplicate.
@app.post("/courses/{course_id}/enroll")
def enroll(course_id: int, student: str):
    course = COURSES.get(course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    if course["seats"] == 0:
        raise HTTPException(status_code=409, detail="No seats left")
    if any(e["course_id"] == course_id and e["student"] == student for e in ENROLLMENTS):
        raise HTTPException(status_code=409, detail="Already enrolled")
    course["seats"] -= 1
    ENROLLMENTS.append({"course_id": course_id, "student": student})
    return {"message": f"{student} enrolled in {course['title']}", "seats_left": course["seats"]}


# A4. JSON can be nested: objects inside objects, lists of values.
@app.get("/course-card/{course_id}")
def course_card(course_id: int):
    course = COURSES.get(course_id)
    if course is None:
        raise HTTPException(404, "Course not found")
    return {
        "course": course,
        "mentor": {"name": "Asha", "city": "Chennai"},
        "tags": ["python", "beginner"],
        "is_published": True,
    }


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Add GET /about that lists six responsibilities of a backend.
@app.get("/about")
def about():
    return {"backend_responsibilities": [
        "business logic", "data storage", "authentication",
        "APIs", "integrations", "security and performance"]}


# Exercise 2: Add GET /enrollments that returns every enrollment.
@app.get("/enrollments")
def list_enrollments():
    return ENROLLMENTS


# Exercise 3: Prices must be calculated on the server. Add
#   GET /courses/{course_id}/price?coupon=UPSYNZ10  -> 10% off with that coupon.
@app.get("/courses/{course_id}/price")
def final_price(course_id: int, coupon: str | None = None):
    course = COURSES.get(course_id)
    if course is None:
        raise HTTPException(404, "Course not found")
    discount = 0.10 if coupon == "UPSYNZ10" else 0.0
    return {"price": course["price"], "discount": discount,
            "final_price": round(course["price"] * (1 - discount), 2)}


# Exercise 4: Add GET /stats with number of courses, total seats left and enrollments.
@app.get("/stats")
def stats():
    return {"courses": len(COURSES),
            "seats_left": sum(c["seats"] for c in COURSES.values()),
            "enrollments": len(ENROLLMENTS)}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What does a backend do?
# Answer: Stores data, applies business rules, handles security and serves
# apps through an API.
#
# Q2. Why must prices and seat checks run on the backend?
# Answer: Anything on the client can be changed by the user; only the server
# can be trusted.
#
# Q3. What format do most APIs use?
# Answer: JSON.
#
# Q4. Which status code did the duplicate enrollment return, and why?
# Answer: 409 Conflict — the request conflicts with existing data.
#
# Q5. Where will data live instead of a dictionary later?
# Answer: In PostgreSQL, through SQLAlchemy.
#
# ============================================================================
# SUMMARY
#   • The backend owns data, rules and security.
#   • Endpoints return Python data that becomes JSON.
#   • Business rules are enforced on the server.
#   • Errors are reported with proper status codes.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/', {}),
    ('GET', '/courses', {}),
    ('POST', '/courses/1/enroll', {'params': {'student': 'Asha'}}),
    ('POST', '/courses/1/enroll', {'params': {'student': 'Asha'}}),
    ('POST', '/courses/2/enroll', {'params': {'student': 'Ravi'}}),
    ('POST', '/courses/9/enroll', {'params': {'student': 'Ravi'}}),
    ('GET', '/course-card/1', {}),
    ('GET', '/about', {}),
    ('GET', '/enrollments', {}),
    ('GET', '/courses/1/price', {'params': {'coupon': 'UPSYNZ10'}}),
    ('GET', '/stats', {}),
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
#   GET /  ->  200
#       {"message":"Backend is running","endpoints":["/courses","/docs"]}
#   GET /courses  ->  200
#       [{"id":1,"title":"Python Basics","price":2999,"seats":2},{"id":2,"title":"SQL Basics","price":1999,"seats":0}]
#   POST /courses/1/enroll  ->  200
#       {"message":"Asha enrolled in Python Basics","seats_left":1}
#   POST /courses/1/enroll  ->  409
#       {"detail":"Already enrolled"}
#   POST /courses/2/enroll  ->  409
#       {"detail":"No seats left"}
#   POST /courses/9/enroll  ->  404
#       {"detail":"Course not found"}
#   GET /course-card/1  ->  200
#       {"course":{"id":1,"title":"Python Basics","price":2999,"seats":1},"mentor":{"name":"Asha","city":"Chennai"},"tags":["python","beginner"],"is_published":true}
#   GET /about  ->  200
#       {"backend_responsibilities":["business logic","data storage","authentication","APIs","integrations","security and performance"]}
#   GET /enrollments  ->  200
#       [{"course_id":1,"student":"Asha"}]
#   GET /courses/1/price  ->  200
#       {"price":2999,"discount":0.1,"final_price":2699.1}
#   GET /stats  ->  200
#       {"courses":2,"seats_left":1,"enrollments":1}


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
