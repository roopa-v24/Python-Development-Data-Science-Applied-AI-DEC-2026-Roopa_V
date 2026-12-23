"""
Unit 5.12 — CRUD API Development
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

app = FastAPI(title="Unit 5.12 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What does CRUD stand for? Map each operation to a method and status
# code.
# Your answer:
#
#

# A2. Why do we use separate Create, Update and Out schemas?
# Your answer:
#
#

# A3. Explain response_model and what it does to returned data.
# Your answer:
#
#

# A4. How would you prevent duplicate records in a CRUD API?
# Your answer:
#
#

# A5. Describe how you would test the full CRUD cycle in /docs.
# Your answer:
#
#

# A6. What are the limitations of storing data in memory?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create StudentCreate (name, email, city), StudentUpdate and StudentOut
# schemas.
# Your code:



# B2. Implement POST /students returning 201 and 409 for a duplicate email.
# Your code:



# B3. Implement GET /students with ?city= filtering and skip/limit paging.
# Your code:



# B4. Implement GET /students/{student_id} with 404.
# Your code:



# B5. Implement PATCH /students/{student_id}.
# Your code:



# B6. Implement DELETE /students/{student_id} returning 204.
# Your code:



# B7. Implement PUT /students/{student_id} as a full replacement.
# Your code:



# B8. Implement GET /students-stats returning the number of students per city.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a complete in-memory CRUD API for a library with two resources —
# books and members — plus POST /members/{id}/borrow/{book_id} and POST
# /members/{id}/return/{book_id}, preventing borrowing an already-borrowed
# book (409) and limiting each member to 3 books.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
