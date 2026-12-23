"""
Unit 5.18 — API Testing using Postman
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

app = FastAPI(title="Unit 5.18 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is Postman and why do backend developers use it?
# Your answer:
#
#

# A2. Explain workspaces, collections, requests and environments.
# Your answer:
#
#

# A3. How are variables used in Postman? Give two examples.
# Your answer:
#
#

# A4. Write a Postman test that checks a 201 status and an id field.
# Your answer:
#
#

# A5. How can a script pass a value (like a token) from one request to the
# next?
# Your answer:
#
#

# A6. What is the Collection Runner and when would you use it?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Run your own CRUD API (from Unit 5.12 or 5.14) and create a Postman
# collection for it.
# Your code:



# B2. Create a Local environment with base_url and use {{base_url}} in every
# request.
# Your code:



# B3. Add requests for create, list, get, update and delete.
# Your code:



# B4. Write tests for the status code of every request.
# Your code:



# B5. Write tests that check at least two fields in the create and get
# responses.
# Your code:



# B6. Save the created resource id with pm.environment.set and use it in later
# requests.
# Your code:



# B7. Add a login request that saves the token, and use Bearer {{token}} on
# protected requests.
# Your code:



# B8. Run the whole collection with the Collection Runner and paste the
# summary as comments.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Write a Python function in this file that generates a Postman collection
# (v2.1 JSON) for your API automatically from app.openapi(), with one request
# per endpoint and a status-code test for each, and import it into Postman to
# prove it works.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
