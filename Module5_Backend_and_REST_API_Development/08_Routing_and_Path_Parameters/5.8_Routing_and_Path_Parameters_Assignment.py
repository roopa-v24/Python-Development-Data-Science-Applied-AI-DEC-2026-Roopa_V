"""
Unit 5.8 — Routing and Path Parameters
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

app = FastAPI(title="Unit 5.8 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is routing in a web framework?
# Your answer:
#
#

# A2. Explain path parameters and how FastAPI converts them.
# Your answer:
#
#

# A3. Why does route order matter? Give an example.
# Your answer:
#
#

# A4. How do Path() and Enum improve path parameters?
# Your answer:
#
#

# A5. When should you raise HTTPException(404)?
# Your answer:
#
#

# A6. What is an APIRouter and why use one?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Store five products in a dictionary keyed by id and create GET
# /products/{product_id} with a 404.
# Your code:



# B2. Create GET /products/featured (a fixed route) and make sure it works
# alongside the variable route.
# Your code:



# B3. Create GET /categories/{category} using an Enum of three categories.
# Your code:



# B4. Create GET /products/{product_id}/reviews/{review_no} with review_no >=
# 1 (Path).
# Your code:



# B5. Create GET /users/{username} where username is a string.
# Your code:



# B6. Restrict product_id to 1–999 using Path(ge=…, le=…).
# Your code:



# B7. Move the product routes into an APIRouter with prefix /products and tag
# 'products'.
# Your code:



# B8. Test each route in /docs with valid, missing and invalid values and
# paste three results as comments.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a 'school timetable' API: GET
# /classes/{grade}/{section}/days/{day} where grade is 1–12, section is an
# Enum (A, B, C) and day is an Enum of weekdays. Return that day's periods
# from in-memory data, with clear 404s and 422s.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
