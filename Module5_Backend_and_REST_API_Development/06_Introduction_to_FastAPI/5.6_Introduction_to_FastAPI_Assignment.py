"""
Unit 5.6 — Introduction to FastAPI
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

app = FastAPI(title="Unit 5.6 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is FastAPI? List six of its features.
# Your answer:
#
#

# A2. Explain the roles of Uvicorn, Starlette and Pydantic.
# Your answer:
#
#

# A3. What is ASGI and why does it matter?
# Your answer:
#
#

# A4. Compare FastAPI, Flask and Django.
# Your answer:
#
#

# A5. What is OpenAPI and how does FastAPI use it?
# Your answer:
#
#

# A6. When should you use async def instead of def?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create GET /versions returning the installed FastAPI and Pydantic
# versions.
# Your code:



# B2. Create GET /square/{number} that converts the path value to int and
# returns its square.
# Your code:



# B3. Create GET /bmi?weight_kg=…&height_m=… using float type hints.
# Your code:



# B4. Create a Pydantic model Feedback (name, rating, comment) and POST
# /feedback that echoes it.
# Your code:



# B5. Send invalid data to POST /feedback and paste the 422 response as a
# comment.
# Your code:



# B6. Create an async def endpoint GET /async-time returning the current time.
# Your code:



# B7. Create GET /routes returning the list of documented paths from
# app.openapi().
# Your code:



# B8. Open /docs and /redoc and note three differences (comments).
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Write a 'unit converter' API: GET
# /convert/{category}?value=…&from_unit=…&to_unit=… supporting length, weight
# and temperature, with Enum types for the units so /docs shows dropdowns, and
# proper 400 errors for invalid combinations.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
