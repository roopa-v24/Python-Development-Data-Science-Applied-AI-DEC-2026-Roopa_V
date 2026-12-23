"""
Unit 5.4 — HTTP and HTTPS Fundamentals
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

app = FastAPI(title="Unit 5.4 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Draw and label an HTTP request and an HTTP response.
# Your answer:
#
#

# A2. Explain six HTTP methods and when to use each.
# Your answer:
#
#

# A3. Explain the five status code families with two examples each.
# Your answer:
#
#

# A4. Explain the purpose of the headers Content-Type, Accept, Authorization
# and Location.
# Your answer:
#
#

# A5. Describe the HTTPS (TLS) handshake in simple steps.
# Your answer:
#
#

# A6. Compare HTTP and HTTPS under five headings.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create an /echo endpoint that returns the method, path, query parameters
# and headers it received.
# Your code:



# B2. Create GET /teapot that returns status 418 with a fun message.
# Your code:



# B3. Create GET /cached that sets Cache-Control: max-age=300 and a custom
# X-App-Version header.
# Your code:



# B4. Create POST /notes that returns 201 and a Location header pointing to
# the new note.
# Your code:



# B5. Create DELETE /notes/{note_id} that returns 204.
# Your code:



# B6. Use the browser's DevTools Network tab on your /docs page and note three
# requests with their methods and status codes (comments).
# Your code:



# B7. Use httpx in a function to call https://httpbin.org/get and print the
# status code and response headers.
# Your code:



# B8. Write a function that prints the TLS version and certificate expiry date
# of a website of your choice.
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build GET /inspect that returns a report of the incoming request:
# method, full URL, client IP, all headers, query parameters, cookies and body
# size. Then write a small httpx client that calls it with different methods,
# headers and query strings and prints each report.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
