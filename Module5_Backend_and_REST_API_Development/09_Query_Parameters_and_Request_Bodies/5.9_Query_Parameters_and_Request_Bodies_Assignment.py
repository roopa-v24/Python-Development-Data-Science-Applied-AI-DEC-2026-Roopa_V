"""
Unit 5.9 — Query Parameters and Request Bodies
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

app = FastAPI(title="Unit 5.9 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Differentiate path parameters, query parameters and request bodies.
# Your answer:
#
#

# A2. How do you make a query parameter required or optional?
# Your answer:
#
#

# A3. Explain Query() validation options with examples.
# Your answer:
#
#

# A4. How does FastAPI read a JSON body into a Pydantic model?
# Your answer:
#
#

# A5. Why should filtering and paging use query parameters?
# Your answer:
#
#

# A6. Write the HTTP request for PUT /courses/7?notify=true with a JSON body.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create GET /books with optional ?author= and ?year= filters.
# Your code:



# B2. Add skip and limit to GET /books with Query(ge=0) and Query(ge=1,
# le=20).
# Your code:



# B3. Create GET /books/search?q=… where q is required and at least 3
# characters.
# Your code:



# B4. Accept multiple ?genre= values and return books matching all of them.
# Your code:



# B5. Create a BookIn model and POST /books returning 201 and the new book.
# Your code:



# B6. Create PUT /books/{book_id}?notify=true that replaces a book using a
# body.
# Your code:



# B7. Return 400 from GET /books/year-range when start_year > end_year.
# Your code:



# B8. Send invalid bodies to POST /books and paste two 422 responses as
# comments.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a 'job board' API: GET /jobs with filters (?city=, ?min_salary=,
# ?skill= repeated, ?remote=true), sorting (?sort=salary or -salary) and
# paging (page/size) returning total, page and items; and POST /jobs with a
# validated body.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
