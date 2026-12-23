"""
Unit 5.17 — API Documentation using Swagger UI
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

app = FastAPI(title="Unit 5.17 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is OpenAPI? How does FastAPI produce it?
# Your answer:
#
#

# A2. Compare Swagger UI and ReDoc.
# Your answer:
#
#

# A3. List five ways to improve the generated documentation.
# Your answer:
#
#

# A4. Why are examples in schemas useful?
# Your answer:
#
#

# A5. How and why would you document error responses?
# Your answer:
#
#

# A6. Should production APIs expose /docs? Discuss.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Give your app a title, version, description (with Markdown) and contact.
# Your code:



# B2. Create two tags with descriptions and assign every route to one of them.
# Your code:



# B3. Add a summary, docstring and response_description to three endpoints.
# Your code:



# B4. Add Field examples and a json_schema_extra example to a create schema.
# Your code:



# B5. Document a 404 and a 409 response with an error schema.
# Your code:



# B6. Mark one endpoint as deprecated and hide one with
# include_in_schema=False.
# Your code:



# B7. Move the docs to /api-docs and disable ReDoc.
# Your code:



# B8. Write an endpoint that returns the list of documented paths and their
# summaries from app.openapi().
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Fully document a small 'book store' API (at least six endpoints across
# two tags): every endpoint has a summary, docstring, response model, examples
# and documented error responses. Then download /openapi.json and, in
# comments, explain three things a frontend developer can learn from it
# without reading your code.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
