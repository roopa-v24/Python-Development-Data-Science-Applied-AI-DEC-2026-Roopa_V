"""
Unit 5.14 — SQLAlchemy ORM and Database Operations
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

app = FastAPI(title="Unit 5.14 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Explain the difference between SQLAlchemy models and Pydantic schemas.
# Your answer:
#
#

# A2. Describe the steps to create a record with the ORM.
# Your answer:
#
#

# A3. How do you filter, sort and page with select()?
# Your answer:
#
#

# A4. What does ConfigDict(from_attributes=True) do?
# Your answer:
#
#

# A5. Explain one-to-many relationships with relationship() and ForeignKey.
# Your answer:
#
#

# A6. Why use Alembic migrations instead of create_all in production?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Define a Student model (id, name, email unique, city, created_at) and
# create the table on startup.
# Your code:



# B2. Write StudentCreate, StudentUpdate and StudentOut (from_attributes)
# schemas.
# Your code:



# B3. Implement POST /students with a 409 for duplicate emails.
# Your code:



# B4. Implement GET /students with ?city= filtering, ordering by name and
# skip/limit.
# Your code:



# B5. Implement GET, PATCH and DELETE /students/{student_id}.
# Your code:



# B6. Add a Course model and an Enrollment model linking students and courses.
# Your code:



# B7. Implement POST /students/{id}/enroll/{course_id} and GET
# /students/{id}/courses.
# Your code:



# B8. Implement GET /reports/top-cities returning the number of students per
# city using func.count.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a database-backed blog API with Author and Post models (one-to-
# many): full CRUD for posts, GET /authors/{id}/posts, search posts by title
# (?q=, case-insensitive), and GET /stats returning posts per author ordered
# by count.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
