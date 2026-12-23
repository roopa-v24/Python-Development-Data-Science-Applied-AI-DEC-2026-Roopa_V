"""
Unit 5.4 — HTTP and HTTPS Fundamentals
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Read the parts of HTTP requests and responses
  • Use methods, headers and status codes
  • Return custom headers and status codes from FastAPI
  • Inspect an HTTPS certificate

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" httpx
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import ssl
import socket

from fastapi import FastAPI, Request, Response

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="HTTP Explorer")


# A1. Echo the request back: method, path, query, headers and body.
@app.api_route("/echo", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
async def echo(request: Request):
    body = (await request.body()).decode() or None
    return {
        "method": request.method,
        "path": request.url.path,
        "query": dict(request.query_params),
        "content_type": request.headers.get("content-type"),
        "body": body,
    }


# A2. Responses have a status code, headers and a body.
@app.get("/with-headers")
def with_headers(response: Response):
    response.headers["X-Course"] = "Backend Development"
    response.headers["Cache-Control"] = "max-age=60"
    return {"message": "Check the response headers"}


# A3. Return any status code to see how clients react.
@app.get("/status/{code}")
def status_demo(code: int):
    return Response(status_code=code, content=f"You asked for status {code}")


# A4. HTTPS: look at a real website's TLS certificate (needs internet).
#     Run:  python <this file> https
def show_certificate(host: str = "www.python.org"):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=10) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as tls:
            cert = tls.getpeercert()
            print("TLS version :", tls.version())
            print("Issued to   :", dict(x[0] for x in cert["subject"]).get("commonName"))
            print("Issued by   :", dict(x[0] for x in cert["issuer"]).get("organizationName"))
            print("Valid until :", cert["notAfter"])


MODES = {"https": show_certificate}


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Create GET /needs-json that returns 415 if the client's Accept
#             header doesn't allow JSON.
@app.get("/needs-json")
def needs_json(request: Request, response: Response):
    accept = request.headers.get("accept", "*/*")
    if "json" not in accept and "*/*" not in accept:
        response.status_code = 415
        return {"error": "This endpoint only returns JSON"}
    return {"ok": True}


# Exercise 2: Create POST /items that returns 201 and a Location header.
@app.post("/items", status_code=201)
def create_item(response: Response):
    response.headers["Location"] = "/items/42"
    return {"id": 42}


# Exercise 3: Create DELETE /items/{item_id} that returns 204 with no body.
@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    return Response(status_code=204)

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Name the three parts of an HTTP response.
# Answer: Status line (code), headers, body.
#
# Q2. Which header says what format the body is in?
# Answer: Content-Type.
#
# Q3. Which status code means 'created'? 'not found'? 'server error'?
# Answer: 201, 404, 500.
#
# Q4. What does HTTPS add to HTTP?
# Answer: TLS encryption and a verified server identity (certificate).
#
# Q5. Which default ports do HTTP and HTTPS use?
# Answer: 80 and 443.
#
# ============================================================================
# SUMMARY
#   • Requests: method, path, headers, body. Responses: status, headers, body.
#   • Status code families: 2xx success, 4xx client error, 5xx server error.
#   • Headers carry metadata such as Content-Type and Location.
#   • HTTPS encrypts traffic and proves the server's identity.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/echo', {'params': {'q': 'fastapi'}}),
    ('POST', '/echo', {'json': {'title': 'SQL Basics'}}),
    ('DELETE', '/echo', {}),
    ('GET', '/with-headers', {}),
    ('GET', '/status/404', {}),
    ('GET', '/status/201', {}),
    ('GET', '/needs-json', {'headers': {'Accept': 'text/html'}}),
    ('POST', '/items', {}),
    ('DELETE', '/items/42', {}),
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
#   GET /echo  ->  200
#       {"method":"GET","path":"/echo","query":{"q":"fastapi"},"content_type":null,"body":null}
#   POST /echo  ->  200
#       {"method":"POST","path":"/echo","query":{},"content_type":"application/json","body":"{\"title\":\"SQL Basics\"}"}
#   DELETE /echo  ->  200
#       {"method":"DELETE","path":"/echo","query":{},"content_type":null,"body":null}
#   GET /with-headers  ->  200
#       {"message":"Check the response headers"}
#   GET /status/404  ->  404
#       You asked for status 404
#   GET /status/201  ->  201
#       You asked for status 201
#   GET /needs-json  ->  415
#       {"error":"This endpoint only returns JSON"}
#   POST /items  ->  201
#       {"id":42}
#   DELETE /items/42  ->  204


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
