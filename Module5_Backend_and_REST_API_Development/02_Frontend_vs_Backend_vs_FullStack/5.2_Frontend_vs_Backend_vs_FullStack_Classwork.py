"""
Unit 5.2 — Frontend vs Backend vs Full-Stack
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • See a frontend and a backend working together
  • Serve a small HTML page that calls a JSON API
  • Enable CORS for a separate frontend
  • Identify which code runs where

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Frontend + Backend Demo")

# A1. CORS: a frontend served from another origin (e.g. a React dev server on
#     http://localhost:5173) may call this API only if we allow it.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5500"],
    allow_methods=["*"],
    allow_headers=["*"],
)

COURSES = [
    {"id": 1, "title": "Python Basics", "level": "beginner", "price": 2999},
    {"id": 2, "title": "SQL Basics", "level": "beginner", "price": 1999},
    {"id": 3, "title": "FastAPI Essentials", "level": "intermediate", "price": 3499},
]


# A2. BACKEND: a JSON API endpoint. It knows nothing about colours or layout.
@app.get("/api/courses")
def api_courses(level: str | None = None):
    return [c for c in COURSES if level is None or c["level"] == level]


# A3. FRONTEND: HTML + CSS + JavaScript. This text is sent to the browser,
#     and the JavaScript inside it runs IN THE BROWSER and calls /api/courses.
#     Start the server and open http://127.0.0.1:8000 to see it work.
PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>Course Catalogue</title>
<style>
  body { font-family: Arial, sans-serif; margin: 2rem; background: #f1f5fa; }
  .card { background: white; border-radius: 10px; padding: 1rem; margin: .5rem 0; }
  .price { color: #1e88e5; font-weight: bold; }
</style></head>
<body>
  <h1>Upsynz Courses</h1>
  <button onclick="load('')">All</button>
  <button onclick="load('beginner')">Beginner</button>
  <div id="list">Loading…</div>
<script>
  async function load(level) {
    const url = level ? `/api/courses?level=${level}` : "/api/courses";
    const res = await fetch(url);            // frontend -> backend request
    const courses = await res.json();        // JSON from the backend
    document.getElementById("list").innerHTML = courses.map(c =>
      `<div class="card">${c.title} — <span class="price">₹${c.price}</span></div>`).join("");
  }
  load("");
</script>
</body></html>"""


@app.get("/", response_class=HTMLResponse)
def frontend_page():
    return PAGE


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Add a backend endpoint GET /api/courses/{course_id}.
@app.get("/api/courses/{course_id}")
def api_course(course_id: int):
    for c in COURSES:
        if c["id"] == course_id:
            return c
    return {"error": "not found"}  # (Unit 5.11 shows the proper 404 way)


# Exercise 2: Add GET /api/summary returning the number of courses and the
#             cheapest price — work the frontend should NOT do itself.
@app.get("/api/summary")
def api_summary():
    return {"courses": len(COURSES), "cheapest": min(c["price"] for c in COURSES)}


# Exercise 3: Which parts of this file run where?  (answer)
#   • PAGE's HTML/CSS/JavaScript -> downloaded and run in the BROWSER (frontend)
#   • api_courses, api_summary   -> run on the SERVER (backend)
#   • CORSMiddleware             -> server setting that tells browsers who may call

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Where does the JavaScript in PAGE run?
# Answer: In the user's browser — it is frontend code.
#
# Q2. What does /api/courses return?
# Answer: JSON data, with no layout or styling — that is the backend's job.
#
# Q3. Why is CORS needed?
# Answer: Browsers block calls to a different origin unless the API allows
# that origin.
#
# Q4. Name one thing that must never be decided only in the frontend.
# Answer: Prices, permissions or stock — anything that must be trusted.
#
# Q5. What is a full-stack developer?
# Answer: Someone who builds both the frontend and the backend.
#
# ============================================================================
# SUMMARY
#   • Frontend = HTML, CSS, JS in the browser.
#   • Backend = JSON API on the server.
#   • They communicate with HTTP requests and JSON.
#   • CORS controls which frontends may call the API.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/api/courses', {}),
    ('GET', '/api/courses', {'params': {'level': 'intermediate'}}),
    ('GET', '/api/courses/2', {}),
    ('GET', '/api/summary', {}),
    ('OPTIONS', '/api/courses', {'headers': {'Origin': 'http://localhost:5173', 'Access-Control-Request-Method': 'GET'}}),
    ('GET', '/', {}),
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
#   GET /api/courses  ->  200
#       [{"id":1,"title":"Python Basics","level":"beginner","price":2999},{"id":2,"title":"SQL Basics","level":"beginner","price":1999},{"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499}]
#   GET /api/courses  ->  200
#       [{"id":3,"title":"FastAPI Essentials","level":"intermediate","price":3499}]
#   GET /api/courses/2  ->  200
#       {"id":2,"title":"SQL Basics","level":"beginner","price":1999}
#   GET /api/summary  ->  200
#       {"courses":3,"cheapest":1999}
#   OPTIONS /api/courses  ->  200
#       OK
#   GET /  ->  200
#       <!doctype html>
#   <html><head><meta charset="utf-8"><title>Course Catalogue</title>
#   <style>
#     body { font-family: Arial, sans-serif; margin: 2rem; background: #f1f5fa; }
#     .card { background: white; border-radius: 10px; padding: 1rem; margin: .5rem 0; }
#     .price { color: #1e88e5; font-weight: bold; }
#    ...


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
