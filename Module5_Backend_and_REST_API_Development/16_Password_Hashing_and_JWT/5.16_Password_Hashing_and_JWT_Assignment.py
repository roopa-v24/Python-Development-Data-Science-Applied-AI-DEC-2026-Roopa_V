"""
Unit 5.16 — Password Hashing and JWT Basics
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

app = FastAPI(title="Unit 5.16 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. What is password hashing? Why are MD5 and SHA-256 unsuitable for
# passwords?
# Your answer:
#
#

# A2. Explain salting and why it matters.
# Your answer:
#
#

# A3. Describe the structure of a JWT and what each part contains.
# Your answer:
#
#

# A4. Explain the claims sub, exp and iat.
# Your answer:
#
#

# A5. Why must the SECRET_KEY be kept secret, and where should it be stored?
# Your answer:
#
#

# A6. Describe what happens on the server when a request carries an expired
# token.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Write hash_password and verify_password with pwdlib and show that two
# hashes of the same password differ.
# Your code:



# B2. Create POST /register that stores a hashed password and returns the user
# without it (response_model).
# Your code:



# B3. Create POST /token that verifies the password and returns a JWT with
# sub, role and a 15-minute exp.
# Your code:



# B4. Write get_current_user that returns 401 for invalid or expired tokens.
# Your code:



# B5. Create GET /me protected by get_current_user.
# Your code:



# B6. Create GET /admin/users that only admins can call (403 otherwise).
# Your code:



# B7. Create an endpoint that decodes a token without verification and explain
# in a comment why this is only for debugging.
# Your code:



# B8. Read SECRET_KEY from an environment variable and generate a strong key
# with the secrets module.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Add refresh tokens: POST /token returns a 15-minute access token and a
# 7-day refresh token (with a 'type' claim); POST /refresh accepts a valid
# refresh token and returns a new access token; access tokens must be rejected
# by /refresh and refresh tokens rejected by protected routes.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
