"""
Unit 5.7 — Creating the First FastAPI Application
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

app = FastAPI(title="Unit 5.7 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. List the steps to create and run your first FastAPI application.
# Your answer:
#
#

# A2. Explain each part of a path operation (decorator, path, function, return
# value).
# Your answer:
#
#

# A3. Compare fastapi dev and uvicorn main:app --reload.
# Your answer:
#
#

# A4. What are /docs, /redoc and /openapi.json?
# Your answer:
#
#

# A5. When would you use async def instead of def?
# Your answer:
#
#

# A6. What happens if you run 'python main.py' without starting a server?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create an app with title 'My First API' and version 1.0.0.
# Your code:



# B2. Add GET / returning a welcome message.
# Your code:



# B3. Add GET /profile returning your name, college and three skills (a list).
# Your code:



# B4. Add GET /books returning a list of three book dictionaries.
# Your code:



# B5. Add GET /books/count and GET /books/titles.
# Your code:



# B6. Add GET /health returning {"status": "ok"}.
# Your code:



# B7. Run the app and call every endpoint from /docs; paste one response for
# each as comments.
# Your code:



# B8. Change a message, save and confirm the server reloads (when using
# fastapi dev or --reload).
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a 'personal portfolio API' with at least six endpoints (about,
# skills, projects, education, contact, health), each returning well-
# structured JSON, with a meaningful title, version and description shown in
# /docs.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
