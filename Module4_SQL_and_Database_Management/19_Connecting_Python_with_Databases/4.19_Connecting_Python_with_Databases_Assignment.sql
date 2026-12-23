-- ==========================================================================
--  Unit 4.19 — Connecting Python with Databases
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

-- A1. Explain the steps of the Python DB-API workflow.
-- Your answer:
--
--

-- A2. What is SQL injection? Show an example and the fix.
-- Your answer:
--
--

-- A3. Differentiate fetchone, fetchmany and fetchall.
-- Your answer:
--
--

-- A4. Explain executemany with a use case.
-- Your answer:
--
--

-- A5. How do you connect to PostgreSQL from Python? Write the code.
-- Your answer:
--
--

-- A6. How can pandas be used together with SQL databases?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Create a role report_app that can only SELECT from orders and
-- customers; prove it with has_table_privilege.
-- Your SQL:



-- B2. Write a prepared statement that finds employees by department id and
-- run it for two departments.
-- Your SQL:



-- B3. Write a prepared INSERT for products (sku, name, category, price) and
-- add two products with it.
-- Your SQL:



-- B4. Show the query that an injection attack would produce for the input
-- ' OR 1=1 --  and explain (in comments) why parameters prevent it.
-- Your SQL:



-- B5. Insert five employees in one multi-row INSERT and return their ids.
-- Your SQL:



-- B6. Write (as a comment) the psql \copy command to load a CSV of
-- customers.
-- Your SQL:



-- B7. Write the GROUP BY query a Python script would use for a monthly
-- sales report.
-- Your SQL:



-- B8. Write (as comments) a short psycopg Python snippet that runs one of
-- your prepared queries with %s placeholders.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Design the database side of a 'customer manager' app: a role
-- customer_app with only the privileges it needs, and prepared statements
-- for list customers, search by city, add customer and show a customer's
-- orders. Execute each one at least once, and write as comments the Python
-- (psycopg) calls that would use them.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
