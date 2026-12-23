"""
Unit 5.7 — Creating the First FastAPI Application
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Create a FastAPI app and path operations
  • Run it with the FastAPI CLI or Uvicorn
  • Return dictionaries and lists as JSON
  • Explore /docs, /redoc and /openapi.json

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

# A1. The application object. title and version appear in /docs.
app = FastAPI(title="Course Catalogue API", version="0.1.0")

# A2. Some data to return (a list of dictionaries).
COURSES = [
    {"id": 1, "title": "Python Basics", "level": "beginner"},
    {"id": 2, "title": "SQL Basics", "level": "beginner"},
]


# A3. A path operation: decorator (method + path) + function.
@app.get("/")
def home():
    return {"message": "Welcome to the Course API"}


@app.get("/courses")
def list_courses():
    return COURSES


@app.get("/health")
def health():
    return {"status": "ok"}


# A4. Running the app — three options:
#     fastapi dev <file>.py            (needs a simple file name like main.py)
#     uvicorn main:app --reload        (module:object)
#     python <this file>               (uses the uvicorn.run() call at the bottom)


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Add GET /about with your name, course and city.
@app.get("/about")
def about():
    return {"name": "Asha", "course": "Backend Development", "city": "Chennai"}


# Exercise 2: Add GET /courses/count returning how many courses there are.
@app.get("/courses/count")
def course_count():
    return {"count": len(COURSES)}


# Exercise 3: Add GET /courses/titles returning only the titles.
@app.get("/courses/titles")
def course_titles():
    return [c["title"] for c in COURSES]


# Exercise 4: Return a plain number and a plain string — both become JSON.
@app.get("/answer")
def answer():
    return 42


@app.get("/motto")
def motto():
    return "Learn. Build. Ship."

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What does @app.get("/courses") do?
# Answer: Registers the function below it to handle GET requests to /courses.
#
# Q2. What happens to a returned dictionary?
# Answer: FastAPI converts it to a JSON response with status 200.
#
# Q3. Which command starts a reloading development server for main.py?
# Answer: fastapi dev main.py (or uvicorn main:app --reload).
#
# Q4. Where are the interactive docs?
# Answer: http://127.0.0.1:8000/docs (and /redoc).
#
# Q5. What status code does an unknown path return?
# Answer: 404 Not Found.
#
# ============================================================================
# SUMMARY
#   • app = FastAPI() creates the application.
#   • Decorators connect methods and paths to functions.
#   • Returned Python data becomes JSON.
#   • Docs are available at /docs and /redoc automatically.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/', {}),
    ('GET', '/courses', {}),
    ('GET', '/health', {}),
    ('GET', '/about', {}),
    ('GET', '/courses/count', {}),
    ('GET', '/courses/titles', {}),
    ('GET', '/answer', {}),
    ('GET', '/motto', {}),
    ('GET', '/does-not-exist', {}),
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
#       {"message":"Welcome to the Course API"}
#   GET /courses  ->  200
#       [{"id":1,"title":"Python Basics","level":"beginner"},{"id":2,"title":"SQL Basics","level":"beginner"}]
#   GET /health  ->  200
#       {"status":"ok"}
#   GET /about  ->  200
#       {"name":"Asha","course":"Backend Development","city":"Chennai"}
#   GET /courses/count  ->  200
#       {"count":2}
#   GET /courses/titles  ->  200
#       ["Python Basics","SQL Basics"]
#   GET /answer  ->  200
#       42
#   GET /motto  ->  200
#       "Learn. Build. Ship."
#   GET /does-not-exist  ->  404
#       {"detail":"Not Found"}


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
