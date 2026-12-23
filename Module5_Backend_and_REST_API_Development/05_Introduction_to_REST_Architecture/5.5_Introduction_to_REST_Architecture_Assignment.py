"""
Unit 5.5 — Introduction to REST Architecture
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

app = FastAPI(title="Unit 5.5 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is REST? Who introduced it?
# Your answer:
#
#

# A2. Explain the six REST constraints.
# Your answer:
#
#

# A3. Why should URLs contain nouns and not verbs? Give two examples.
# Your answer:
#
#

# A4. Design URLs and methods for full CRUD on students.
# Your answer:
#
#

# A5. What is a nested resource? When would you use one?
# Your answer:
#
#

# A6. Compare REST and GraphQL.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Store at least six books in a dictionary.
# Your code:



# B2. Create GET /v1/books with ?author= filtering.
# Your code:



# B3. Add page and size query parameters and return items, total, page and
# size.
# Your code:



# B4. Create GET /v1/books/{book_id} returning 404 when missing.
# Your code:



# B5. Create DELETE /v1/books/{book_id} returning 204.
# Your code:



# B6. Create GET /v1/authors/{name}/books as a nested resource.
# Your code:



# B7. Add ?sort=title or ?sort=-year sorting with a 400 error for invalid
# fields.
# Your code:



# B8. In comments, rewrite five RPC-style URLs of your choice in REST style.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Design and implement a RESTful API for a movie-ticket system (movies,
# shows, bookings) using in-memory data: list and filter shows by date, view a
# show's bookings (nested), create a booking (201) and cancel it (204).
# Document your URL design in comments.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
