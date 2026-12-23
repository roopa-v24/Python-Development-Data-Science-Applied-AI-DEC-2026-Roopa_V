"""
Unit 5.10 — Pydantic Models and Data Validation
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

app = FastAPI(title="Unit 5.10 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is Pydantic and why does FastAPI use it?
# Your answer:
#
#

# A2. List six Field() constraints with examples.
# Your answer:
#
#

# A3. Explain how a field_validator works.
# Your answer:
#
#

# A4. How are nested models validated? Give an example.
# Your answer:
#
#

# A5. Read a 422 response and explain loc, msg and input.
# Your answer:
#
#

# A6. Why should API input and output schemas be different?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create a ProductCreate model: name (2–60 chars), price > 0, stock >= 0,
# category from a fixed pattern.
# Your code:



# B2. Create POST /products using ProductCreate and return a ProductOut with
# an id.
# Your code:



# B3. Create ProductUpdate (all optional) and PATCH /products/{id} using
# exclude_unset.
# Your code:



# B4. Create a CustomerIn model with EmailStr and a validator that title-cases
# the name.
# Your code:



# B5. Add a validator that accepts only 6-digit Indian PIN codes.
# Your code:



# B6. Create nested models Order → list of OrderItem (product_id, qty > 0) and
# an endpoint that returns the total quantity.
# Your code:



# B7. Validate a dictionary with model_validate inside an endpoint and return
# the cleaned data.
# Your code:



# B8. Send three invalid bodies and paste the 422 responses as comments,
# explaining each error.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Design the schemas for a hospital appointment system (PatientCreate with
# age 0–120 and mobile validation, AppointmentCreate with a future date and a
# doctor Enum, AppointmentOut) and implement POST and PATCH endpoints that use
# them.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
