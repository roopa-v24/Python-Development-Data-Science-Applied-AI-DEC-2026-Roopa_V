"""
Unit 5.13 — PostgreSQL Integration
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

app = FastAPI(title="Unit 5.13 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Why does an API need a database instead of in-memory data?
# Your answer:
#
#

# A2. Explain each part of the URL
# postgresql+psycopg://user:pass@localhost:5432/db.
# Your answer:
#
#

# A3. What are the engine, a session and SessionLocal?
# Your answer:
#
#

# A4. Explain how get_db works with yield and finally.
# Your answer:
#
#

# A5. What is dependency injection in FastAPI?
# Your answer:
#
#

# A6. Why are named parameters in text() important?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create a PostgreSQL database for the assignment and write the engine,
# SessionLocal and get_db.
# Your code:



# B2. Create a students table (id, name, email unique, city) on startup with
# raw SQL.
# Your code:



# B3. Create GET /db-check returning the PostgreSQL server version.
# Your code:



# B4. Create GET /students with an optional ?city= filter using a named
# parameter.
# Your code:



# B5. Create GET /students/{student_id} with 404.
# Your code:



# B6. Create POST /students using INSERT … RETURNING id and return 409 for a
# duplicate email.
# Your code:



# B7. Create DELETE /students/{student_id} using rowcount to return 404 or
# 204.
# Your code:



# B8. Read DATABASE_URL from an environment variable and show how to switch to
# SQLite in a comment.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Add an orders table (id, student_id FK, amount, created_at) and
# endpoints POST /students/{id}/orders and GET /students/{id}/summary that
# returns the student's name, order count and total amount using a single JOIN
# + GROUP BY query with parameters.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
