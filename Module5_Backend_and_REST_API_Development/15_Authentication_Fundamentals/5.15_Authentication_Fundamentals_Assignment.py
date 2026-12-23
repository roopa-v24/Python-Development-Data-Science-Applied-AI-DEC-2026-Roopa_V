"""
Unit 5.15 — Authentication Fundamentals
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

app = FastAPI(title="Unit 5.15 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Differentiate authentication and authorisation with examples.
# Your answer:
#
#

# A2. When should an API return 401 and when 403?
# Your answer:
#
#

# A3. Compare sessions, API keys, bearer tokens and OAuth social login.
# Your answer:
#
#

# A4. Describe the token-based login flow step by step.
# Your answer:
#
#

# A5. How do FastAPI dependencies protect routes?
# Your answer:
#
#

# A6. List six security rules for authentication.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Protect GET /reports/daily with an X-API-Key header checked against an
# environment variable.
# Your code:



# B2. Create a USERS dictionary with three users and roles (admin, mentor,
# student).
# Your code:



# B3. Create POST /token using OAuth2PasswordRequestForm that returns a fake
# token.
# Your code:



# B4. Write get_current_user that returns 401 for unknown tokens.
# Your code:



# B5. Create GET /me returning the current user without the password.
# Your code:



# B6. Write require_role(role) and protect POST /courses so only mentors and
# admins can create courses.
# Your code:



# B7. Protect DELETE /courses/{id} so only admins can delete.
# Your code:



# B8. Log in through the Authorize button in /docs and paste one 401 and one
# 403 response as comments.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Add 'login attempt limiting': after 3 wrong passwords for the same
# email, POST /token returns 429 Too Many Requests for that email until a
# successful admin reset at POST /admin/unlock/{email} (admin only).
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
