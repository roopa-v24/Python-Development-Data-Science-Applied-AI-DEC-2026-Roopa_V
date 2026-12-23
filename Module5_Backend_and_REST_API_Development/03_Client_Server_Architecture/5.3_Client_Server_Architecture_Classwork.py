"""
Unit 5.3 — Client-Server Architecture
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Run a server and call it from a separate client
  • Inspect who the client is: address, headers, user agent
  • Understand stateless requests
  • Measure request–response time

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" httpx
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import time

from fastapi import FastAPI, Request

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

# A1. The SERVER: waits for requests on host 127.0.0.1, port 8000.
app = FastAPI(title="Client-Server Demo")
SERVER_STARTED = time.time()


@app.get("/")
def hello():
    return {"message": "Hello from the server"}


# A2. Every request tells the server about the client.
@app.get("/whoami")
def whoami(request: Request):
    return {
        "client_host": request.client.host if request.client else None,
        "method": request.method,
        "path": request.url.path,
        "user_agent": request.headers.get("user-agent"),
    }


# A3. Stateless: the server keeps no memory of earlier requests.
#     Each request must carry everything it needs (here: the name).
@app.get("/greet")
def greet(name: str = "guest"):
    return {"greeting": f"Hello, {name}!"}


# A4. Servers report health and uptime — load balancers use endpoints like this.
@app.get("/health")
def health():
    return {"status": "ok", "uptime_seconds": round(time.time() - SERVER_STARTED)}


# A5. The CLIENT: a separate program that sends requests over the network.
#     Terminal 1:  python <this file>          (starts the server)
#     Terminal 2:  python <this file> client   (runs this client)
def run_client(base_url: str = "http://127.0.0.1:8000"):
    import httpx
    with httpx.Client(base_url=base_url, headers={"User-Agent": "upsynz-client/1.0"}) as c:
        for path in ["/", "/whoami", "/greet?name=Asha", "/health"]:
            start = time.perf_counter()
            r = c.get(path)
            ms = (time.perf_counter() - start) * 1000
            print(f"GET {path:18} {r.status_code}  {ms:6.1f} ms  {r.json()}")


MODES = {"client": run_client}


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: Add GET /time that returns the server's current time —
#             proving the answer comes from the server, not the client.
@app.get("/time")
def server_time():
    return {"server_time": time.strftime("%H:%M:%S")}


# Exercise 2: Add GET /headers that returns every request header the client sent.
@app.get("/headers")
def headers(request: Request):
    return dict(request.headers)


# Exercise 3: Add GET /add?a=…&b=… — a stateless calculation.
@app.get("/add")
def add(a: float, b: float):
    return {"a": a, "b": b, "sum": a + b}

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. Which side starts every conversation?
# Answer: The client.
#
# Q2. What does 'stateless' mean?
# Answer: Each request carries everything needed; the server keeps no per-
# client memory between requests.
#
# Q3. What is 127.0.0.1?
# Answer: The loopback address — this same computer (localhost).
#
# Q4. Why does the client and server run in two terminals?
# Answer: They are separate programs; the client talks to the server over the
# network.
#
# Q5. Name two kinds of clients other than a browser.
# Answer: Mobile apps, Postman, scripts, other servers.
#
# ============================================================================
# SUMMARY
#   • Clients send requests; servers listen and respond.
#   • Servers are reached by host and port.
#   • Requests carry information about the client in headers.
#   • REST servers are stateless.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('GET', '/', {}),
    ('GET', '/whoami', {'headers': {'User-Agent': 'upsynz-demo'}}),
    ('GET', '/greet', {'params': {'name': 'Asha'}}),
    ('GET', '/greet', {}),
    ('GET', '/add', {'params': {'a': 2.5, 'b': 4}}),
    ('GET', '/headers', {'headers': {'X-Course': 'backend'}}),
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
#       {"message":"Hello from the server"}
#   GET /whoami  ->  200
#       {"client_host":"testclient","method":"GET","path":"/whoami","user_agent":"upsynz-demo"}
#   GET /greet  ->  200
#       {"greeting":"Hello, Asha!"}
#   GET /greet  ->  200
#       {"greeting":"Hello, guest!"}
#   GET /add  ->  200
#       {"a":2.5,"b":4.0,"sum":6.5}
#   GET /headers  ->  200
#       {"host":"testserver","accept":"*/*","accept-encoding":"gzip, deflate","connection":"keep-alive","user-agent":"testclient","x-course":"backend"}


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
