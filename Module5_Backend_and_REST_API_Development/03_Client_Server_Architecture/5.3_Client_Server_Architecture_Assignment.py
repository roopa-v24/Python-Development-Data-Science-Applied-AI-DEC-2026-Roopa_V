"""
Unit 5.3 — Client-Server Architecture
ASSIGNMENT
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Instructions
  • Section A: answer in the comment lines under each question.
  • Sections B and C: write your code where marked. All endpoints go on the
    'app' object below, so you can test everything at http://127.0.0.1:8000/docs.
  • Run with:  python <this file>
  • Submit this .py file. Make sure it starts without errors.

Name: ______________________   Roll No.: __________   Date: __________
"""

from fastapi import FastAPI

app = FastAPI(title="Unit 5.3 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Define client and server with examples.
# Your answer:
#
#

# A2. Describe the journey of a request from DNS lookup to response.
# Your answer:
#
#

# A3. Explain 2-tier and 3-tier architectures.
# Your answer:
#
#

# A4. Compare stateful and stateless servers.
# Your answer:
#
#

# A5. What are host and port? Label the parts of
# http://127.0.0.1:8000/greet?name=Asha.
# Your answer:
#
#

# A6. How do load balancers and caching help servers handle many clients?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create GET /ping returning {"pong": true}.
# Your code:



# B2. Create GET /client-info returning the client's IP address and user
# agent.
# Your code:



# B3. Create GET /multiply?a=…&b=… as a stateless calculation.
# Your code:



# B4. Write a run_client() function with httpx that calls your three endpoints
# and prints status codes.
# Your code:



# B5. Make your client print how many milliseconds each request took.
# Your code:



# B6. Run the server and the client in two terminals and paste the client
# output as comments.
# Your code:



# B7. Create GET /health returning status and server uptime.
# Your code:



# B8. Call your API from a browser, from Postman and from your client; note
# the different user agents in comments.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Write a client that calls GET /health 20 times and reports the minimum,
# maximum and average response time, then explain in comments what could make
# response times grow on a busy server and how you would scale it.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
