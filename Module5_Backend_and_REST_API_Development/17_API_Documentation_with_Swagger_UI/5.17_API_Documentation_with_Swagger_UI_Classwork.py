"""
Unit 5.17 — API Documentation using Swagger UI
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Add app metadata, tags and descriptions
  • Document endpoints with summaries, docstrings and responses
  • Provide examples in schemas
  • Customise or disable the docs URLs

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

# A1. App-level metadata and tag descriptions (Markdown allowed).
tags_metadata = [
    {"name": "courses", "description": "Create and browse **courses**."},
    {"name": "health", "description": "Service status checks."},
]

app = FastAPI(
    title="Upsynz Course Catalogue API",
    version="1.0.0",
    description="API for **courses**, students and enrollments.\n\n* Base URL: `/v1`\n* JSON everywhere",
    contact={"name": "Upsynz Team", "email": "dev@upsynz.com"},
    openapi_tags=tags_metadata,
)


# A2. Examples make 'Try it out' realistic.
class CourseCreate(BaseModel):
    title: str = Field(min_length=3, description="Course name", examples=["SQL Basics"])
    level: str = Field(default="beginner", examples=["beginner"])
    price: float = Field(gt=0, description="Price in INR", examples=[1999])

    model_config = ConfigDict(json_schema_extra={
        "examples": [{"title": "Python for Automation", "level": "intermediate", "price": 3999}]})


class CourseOut(CourseCreate):
    id: int


class ErrorOut(BaseModel):
    detail: str


DB = {1: CourseOut(id=1, title="Python Basics", level="beginner", price=2999)}


# A3. Document each endpoint: tags, summary, docstring, response description.
@app.get("/v1/courses", tags=["courses"], summary="List courses", response_model=list[CourseOut],
         response_description="All courses, newest last")
def list_courses():
    """Return every course in the catalogue."""
    return list(DB.values())


@app.get("/v1/courses/{course_id}", tags=["courses"], summary="Get one course", response_model=CourseOut,
         responses={404: {"model": ErrorOut, "description": "Course not found"}})
def get_course(course_id: int):
    """
    Return a single course by its **id**.

    - Returns **404** if the course does not exist.
    """
    if course_id not in DB:
        raise HTTPException(404, "Course not found")
    return DB[course_id]


@app.post("/v1/courses", tags=["courses"], summary="Create a course", response_model=CourseOut, status_code=201)
def create_course(data: CourseCreate):
    """Add a new course. The **title** must be at least 3 characters."""
    course = CourseOut(id=max(DB) + 1, **data.model_dump())
    DB[course.id] = course
    return course


# A4. Mark old endpoints as deprecated (shown crossed out in /docs).
@app.get("/v0/courses", tags=["courses"], deprecated=True, summary="Old list endpoint")
def old_list():
    return list(DB.values())


@app.get("/health", tags=["health"], summary="Health check")
def health():
    return {"status": "ok"}


# A5. Hide an internal endpoint from the docs.
@app.get("/internal/metrics", include_in_schema=False)
def metrics():
    return {"requests": 1234}


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Summarise what the OpenAPI schema contains.
@app.get("/docs-summary", tags=["health"])
def docs_summary():
    schema = app.openapi()
    return {
        "title": schema["info"]["title"], "version": schema["info"]["version"],
        "tags": [t["name"] for t in schema.get("tags", [])],
        "endpoints": {path: [op.get("summary") for op in ops.values()] for path, ops in schema["paths"].items()},
        "schemas": sorted(schema["components"]["schemas"]),
    }


# Exercise 2: Is /internal/metrics documented?  (No: include_in_schema=False)
@app.get("/is-documented", tags=["health"])
def is_documented(path: str):
    return {"path": path, "documented": path in app.openapi()["paths"]}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Where are Swagger UI and ReDoc served by default?
# Answer: /docs and /redoc; the schema is at /openapi.json.
#
# Q2. How do you group endpoints in the docs?
# Answer: With tags=[…] on routes, described in openapi_tags.
#
# Q3. Where does an endpoint's description come from?
# Answer: Its docstring (or the description parameter).
#
# Q4. How do you document a 404 response?
# Answer: responses={404: {"model": ErrorOut, "description": …}}.
#
# Q5. How do you hide an endpoint from the docs?
# Answer: include_in_schema=False.
#
# ============================================================================
# SUMMARY
#   • FastAPI generates OpenAPI docs from code.
#   • Metadata, tags and docstrings make docs clear.
#   • Examples fill Try it out with realistic data.
#   • Document errors with responses=; hide internals with include_in_schema=False.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/docs-summary', {}),
    ('GET', '/is-documented', {'params': {'path': '/internal/metrics'}}),
    ('GET', '/is-documented', {'params': {'path': '/v1/courses'}}),
    ('GET', '/v1/courses/7', {}),
    ('POST', '/v1/courses', {'json': {'title': 'SQL Basics', 'price': 1999}}),
    ('GET', '/docs', {}),
    ('GET', '/redoc', {}),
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
#   GET /docs-summary  ->  200
#       {"title":"Upsynz Course Catalogue API","version":"1.0.0","tags":["courses","health"],"endpoints":{"/v1/courses":["List courses","Create a course"],"/v1/courses/{course_id}":["Get one course"],"/v0/courses":["Old list endpoint"],"/health":["Health check"],"/docs-summary":["Docs Summary"],"/is-documen ...
#   GET /is-documented  ->  200
#       {"path":"/internal/metrics","documented":false}
#   GET /is-documented  ->  200
#       {"path":"/v1/courses","documented":true}
#   GET /v1/courses/7  ->  404
#       {"detail":"Course not found"}
#   POST /v1/courses  ->  201
#       {"title":"SQL Basics","level":"beginner","price":1999.0,"id":2}
#   GET /docs  ->  200
#       
#       <!DOCTYPE html>
#       <html>
#       <head>
#       <meta name="viewport" content="width=device-width, initial-scale=1.0">
#       <link type="text/css" rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css">
#       <link rel="shortcut icon" href="https://fastapi.tiangolo.com/img/ ...
#   GET /redoc  ->  200
#       
#       <!DOCTYPE html>
#       <html>
#       <head>
#       <title>Upsynz Course Catalogue API - ReDoc</title>
#       <!-- needed for adaptive design -->
#       <meta charset="utf-8"/>
#       <meta name="viewport" content="width=device-width, initial-scale=1">
#       
#       <link href="https://fonts.googleapis.com/css?family= ...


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
