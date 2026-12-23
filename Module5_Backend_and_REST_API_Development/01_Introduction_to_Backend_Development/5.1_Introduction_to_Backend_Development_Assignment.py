"""
Unit 5.1 — Introduction to Backend Development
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

app = FastAPI(title="Unit 5.1 Assignment")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================

# A1. Define backend development. What runs on a backend server?
# Your answer:
#
#

# A2. List six responsibilities of a backend with an example of each.
# Your answer:
#
#

# A3. Explain why business rules such as prices must be enforced on the
# backend.
# Your answer:
#
#

# A4. What is JSON? Write a nested JSON example for a student with two
# courses.
# Your answer:
#
#

# A5. Name four backend languages and one framework for each.
# Your answer:
#
#

# A6. Describe what the backend does when you place an order in a food-
# delivery app.
# Your answer:
#
#

# ============================================================================
# SECTION B — CODING TASKS
# ============================================================================

# B1. Create GET / that returns a welcome message and the list of available
# endpoints.
# Your code:



# B2. Store at least four products in a dictionary and create GET /products.
# Your code:



# B3. Create GET /products/{product_id} that returns one product or a 404
# error.
# Your code:



# B4. Create POST /cart/add?product_id=…&qty=… that refuses quantities above
# available stock (409).
# Your code:



# B5. Create GET /cart that returns the cart items and the total price
# calculated on the server.
# Your code:



# B6. Create GET /products/{product_id}/price?coupon=… with two different
# coupon codes.
# Your code:



# B7. Create GET /stats returning the number of products, total stock and
# items in the cart.
# Your code:



# B8. Return a nested JSON object for GET /store-info (address, contact and
# opening hours).
# Your code:



# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================

# C1. Build a mini 'event booking' backend: events with limited seats, POST
# /events/{id}/book?name=… that prevents overbooking and duplicate bookings,
# GET /events/{id}/bookings, and GET /stats. Test every rule in /docs.
# Your code:




# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
