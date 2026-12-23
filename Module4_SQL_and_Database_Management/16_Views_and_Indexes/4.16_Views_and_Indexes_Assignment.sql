-- ==========================================================================
--  Unit 4.16 — Views and Indexes
--  ASSIGNMENT
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Name: ______________________   Roll No.: __________   Date: __________
--
--  Instructions
--   • Run 00_company_database_postgresql.sql first to get fresh sample data.
--   • Answer Section A in comments (lines starting with --).
--   • Write your SQL for Sections B and C below each question.
--   • Run every query and make sure it works before submitting.
--   • Submit this .sql file with all your answers.
-- ==========================================================================

-- ==========================================================================
--  SECTION A — CONCEPT QUESTIONS (answer in comments)
-- ==========================================================================

-- A1. What is a view? List four benefits.
-- Your answer:
--
--

-- A2. Differentiate a view and a materialized view.
-- Your answer:
--
--

-- A3. How does an index improve query performance? Use the book-index
-- analogy.
-- Your answer:
--
--

-- A4. Which columns are good candidates for indexing, and which are not?
-- Your answer:
--
--

-- A5. What are the costs of indexes?
-- Your answer:
--
--

-- A6. How do you check whether a query uses an index in SQLite and
-- PostgreSQL?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Create a view delivered_orders with order id, customer name, date and
-- total of delivered orders.
-- Your SQL:



-- B2. Use the view to find total delivered revenue per customer.
-- Your SQL:



-- B3. Create a view showing each product with total units sold (0 if never
-- sold).
-- Your SQL:



-- B4. Create a view that shows employee name, city and department but hides
-- salary.
-- Your SQL:



-- B5. Show the EXPLAIN plan for finding big rows by amount, add an index on
-- amount, and show the plan again.
-- Your SQL:



-- B6. Create a composite index on orders(customer_id, order_date).
-- Your SQL:



-- B7. Create a materialized view of revenue per category and refresh it
-- after changing a price.
-- Your SQL:



-- B8. List all views and indexes in the public schema.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Build a 'sales dashboard': three views (revenue by month, revenue by
-- product category, top 3 customers) plus any indexes that would help on a
-- large database. Explain in comments why each index helps and when you
-- would use a materialized view instead.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
