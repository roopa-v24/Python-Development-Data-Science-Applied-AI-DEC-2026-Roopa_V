"""
Unit 5.6 — Introduction to FastAPI
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Recognise FastAPI's main features in code
  • See automatic type conversion and validation
  • Explore the generated OpenAPI schema
  • Know the roles of Uvicorn, Starlette and Pydantic

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]"
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import fastapi
import pydantic
import starlette
from fastapi import FastAPI
from pydantic import BaseModel

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="FastAPI Feature Tour", version="1.0.0")


# A1. Versions of the building blocks: FastAPI sits on Starlette (web) and
#     Pydantic (validation); Uvicorn (ASGI server) runs it.
@app.get("/versions")
def versions():
    return {"fastapi": fastapi.__version__, "starlette": starlette.__version__,
            "pydantic": pydantic.__version__}


# A2. Type hints = automatic conversion. "7" in the URL becomes the int 7,
#     and ?discount=0.1 becomes a float.
@app.get("/courses/{course_id}/price")
def price(course_id: int, discount: float = 0.0):
    base = 1000 * course_id
    return {"course_id": course_id, "type": type(course_id).__name__,
            "final_price": base * (1 - discount)}


# A3. Automatic validation with Pydantic: wrong data -> 422 before your code runs.
class Enrollment(BaseModel):
    student: str
    course_id: int
    paid: bool = False


@app.post("/enrollments", status_code=201)
def enroll(e: Enrollment):
    return {"received": e.model_dump()}


# A4. async def for asynchronous work (e.g. awaiting other APIs).
@app.get("/async-hello")
async def async_hello():
    return {"message": "Hello from an async path operation"}


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Add GET /features listing six FastAPI features.
@app.get("/features")
def features():
    return ["type hints", "automatic validation", "interactive docs",
            "async support", "dependency injection", "OpenAPI standard"]


# Exercise 2: Return the list of paths FastAPI documented in its OpenAPI schema.
@app.get("/documented-paths")
def documented_paths():
    return sorted(app.openapi()["paths"].keys())


# Exercise 3: Add an endpoint whose bool query parameter accepts true/false/1/0.
@app.get("/flags")
def flags(active: bool = True):
    return {"active": active}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Who created FastAPI?
# Answer: Sebastián Ramírez (first released in 2018).
#
# Q2. Which libraries does FastAPI build on?
# Answer: Starlette for the web layer and Pydantic for validation.
#
# Q3. What runs a FastAPI app?
# Answer: An ASGI server such as Uvicorn.
#
# Q4. What happens when /courses/seven/price is called?
# Answer: FastAPI returns 422 because 'seven' is not an integer.
#
# Q5. Where do the interactive docs come from?
# Answer: FastAPI generates an OpenAPI schema from your code; Swagger UI
# displays it.
#
# ============================================================================
# SUMMARY
#   • FastAPI uses type hints for conversion, validation and docs.
#   • Starlette + Pydantic inside, Uvicorn outside.
#   • Invalid input returns 422 automatically.
#   • Both def and async def are supported.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/courses/7/price', {'params': {'discount': '0.1'}}),
    ('GET', '/courses/seven/price', {}),
    ('POST', '/enrollments', {'json': {'student': 'Asha', 'course_id': '3'}}),
    ('POST', '/enrollments', {'json': {'student': 'Asha'}}),
    ('GET', '/async-hello', {}),
    ('GET', '/features', {}),
    ('GET', '/documented-paths', {}),
    ('GET', '/flags', {'params': {'active': '0'}}),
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
#   GET /courses/7/price  ->  200
#       {"course_id":7,"type":"int","final_price":6300.0}
#   GET /courses/seven/price  ->  422
#       {"detail":[{"type":"int_parsing","loc":["path","course_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"seven"}]}
#   POST /enrollments  ->  201
#       {"received":{"student":"Asha","course_id":3,"paid":false}}
#   POST /enrollments  ->  422
#       {"detail":[{"type":"missing","loc":["body","course_id"],"msg":"Field required","input":{"student":"Asha"}}]}
#   GET /async-hello  ->  200
#       {"message":"Hello from an async path operation"}
#   GET /features  ->  200
#       ["type hints","automatic validation","interactive docs","async support","dependency injection","OpenAPI standard"]
#   GET /documented-paths  ->  200
#       ["/async-hello","/courses/{course_id}/price","/documented-paths","/enrollments","/features","/flags","/versions"]
#   GET /flags  ->  200
#       {"active":false}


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
