"""
Unit 5.11 — HTTP Methods and Status Codes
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

app = FastAPI(title="Unit 5.11 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Map each CRUD action to its HTTP method, FastAPI decorator and success
# code.
# Your answer:
#
#

# A2. Explain 400, 401, 403, 404, 409 and 422 with examples.
# Your answer:
#
#

# A3. Why should errors not be returned with status 200?
# Your answer:
#
#

# A4. Compare PUT and PATCH with examples.
# Your answer:
#
#

# A5. What is a 204 response and when is it used?
# Your answer:
#
#

# A6. How do you set the status code of a route in FastAPI?
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create a NoteIn model (title, body) and POST /notes returning 201.
# Your code:



# B2. Return 409 if a note with the same title already exists.
# Your code:



# B3. Create GET /notes/{note_id} with a 404 helper function.
# Your code:



# B4. Create PUT /notes/{note_id} that replaces a note.
# Your code:



# B5. Create PATCH /notes/{note_id} that updates only the sent fields.
# Your code:



# B6. Create DELETE /notes/{note_id} returning 204.
# Your code:



# B7. Create POST /notes/{note_id}/archive that returns 401 without an x_role,
# 403 unless x_role is 'owner'.
# Your code:



# B8. Return 400 when a note's reminder date is in the past.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a 'leave request' API: employees POST requests (from/to dates,
# reason) — 400 if dates are invalid, 409 if they overlap an existing request;
# managers PATCH status to approved/rejected (403 for non-managers); approved
# requests cannot be deleted (409). Use the right status code everywhere.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
