"""
Unit 5.20 — Project Structure and Environment Variables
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

app = FastAPI(title="Unit 5.20 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Why should a growing FastAPI project be split into several files?
# Describe each standard file.
# Your answer:
#
#

# A2. What is an APIRouter and how is it included in the app?
# Your answer:
#
#

# A3. What are environment variables and why are they used for configuration?
# Your answer:
#
#

# A4. Explain how pydantic-settings reads and validates settings.
# Your answer:
#
#

# A5. What is the difference between .env, .env.example and .gitignore?
# Your answer:
#
#

# A6. List the settings that typically differ between development and
# production.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create the folder structure app/ (main.py, config.py, database.py,
# models.py, schemas.py, routers/) for a 'library' API.
# Your code:



# B2. Write a Settings class with app_name, environment, database_url and
# secret_key, reading from .env.
# Your code:



# B3. Write .env, .env.example and .gitignore files (paste them here as
# comments).
# Your code:



# B4. Move database setup into database.py using settings.database_url.
# Your code:



# B5. Create a Book model and BookCreate/BookOut schemas in their files.
# Your code:



# B6. Create routers/books.py with list, create and get endpoints using an
# APIRouter with prefix /books.
# Your code:



# B7. Include the router in main.py and create tables in a lifespan function.
# Your code:



# B8. Write two pytest tests with TestClient for your books endpoints.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Extend the classwork project with a 'students' resource and enrollments
# (students enroll in courses): new models, schemas and a router with full
# CRUD and POST /courses/{id}/enroll, protected appropriately, plus tests.
# Switch between SQLite and PostgreSQL using only environment variables.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
