"""
Unit 5.19 — Error Handling and Response Models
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

app = FastAPI(title="Unit 5.19 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is a response model? How does it protect sensitive data?
# Your answer:
#
#

# A2. Compare response_model_exclude_none and response_model_exclude_unset.
# Your answer:
#
#

# A3. Why define custom exception classes? Show the handler pattern.
# Your answer:
#
#

# A4. How can you change the format of FastAPI's 422 validation errors?
# Your answer:
#
#

# A5. Design a consistent error format and list the codes you would use.
# Your answer:
#
#

# A6. Why must stack traces never be sent to clients?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create UserCreate and UserOut schemas and prove that passwords are never
# returned.
# Your code:



# B2. Create a paged response model with items, total, page and size and use
# it on a list endpoint.
# Your code:



# B3. Create a custom OutOfStockError and a handler that returns 409 with code
# OUT_OF_STOCK.
# Your code:



# B4. Override the HTTPException handler so all errors use {"error": {"code",
# "message"}}.
# Your code:



# B5. Override the RequestValidationError handler to return a simple list of
# field messages.
# Your code:



# B6. Add a catch-all Exception handler that logs the error and returns a safe
# 500.
# Your code:



# B7. Add an endpoint with a deliberate bug and show the safe 500 response
# (comment).
# Your code:



# B8. Use response_model_exclude_none on an endpoint with optional fields and
# show the difference (comment).
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Add a request id to every response: a middleware generates a UUID,
# stores it on request.state and adds an X-Request-ID header; every error
# response includes the same request_id, and the 500 handler logs it so
# support staff can match a user's error report to the server log.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
