"""
Unit 5.2 — Frontend vs Backend vs Full-Stack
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

app = FastAPI(title="Unit 5.2 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Compare frontend and backend under five headings.
# Your answer:
#
#

# A2. What does a full-stack developer do? List the skills needed.
# Your answer:
#
#

# A3. Explain with a diagram how a course list travels from the database to
# the screen.
# Your answer:
#
#

# A4. What is CORS? Why do browsers enforce it?
# Your answer:
#
#

# A5. Describe two popular tech stacks and the role of each part.
# Your answer:
#
#

# A6. For a login feature, list the frontend tasks and the backend tasks.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create GET /api/products returning at least four products as JSON.
# Your code:



# B2. Add a ?category= filter to GET /api/products.
# Your code:



# B3. Serve an HTML page at / that fetches /api/products with JavaScript and
# shows product cards.
# Your code:



# B4. Add buttons on the page that filter by category by calling the API
# again.
# Your code:



# B5. Add GET /api/summary that returns the total stock value calculated on
# the server.
# Your code:



# B6. Add CORSMiddleware allowing only http://localhost:5173.
# Your code:



# B7. Show the total from /api/summary on the HTML page.
# Your code:



# B8. In comments, label each part of your file as frontend or backend code.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a tiny 'to-do' full-stack app in one file: an HTML page with an
# input and a list, and backend endpoints GET /api/todos and POST /api/todos
# (store in a list). The page must add items through the API and refresh the
# list from the API.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
