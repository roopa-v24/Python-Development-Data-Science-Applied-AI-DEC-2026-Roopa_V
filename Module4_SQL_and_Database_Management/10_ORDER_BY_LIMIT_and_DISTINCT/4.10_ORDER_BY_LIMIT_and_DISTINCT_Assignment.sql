-- ==========================================================================
--  Unit 4.10 — ORDER BY, LIMIT and DISTINCT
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

-- A1. Explain ORDER BY with ASC, DESC and multiple columns.
-- Your answer:
--
--

-- A2. Explain LIMIT and OFFSET with an example.
-- Your answer:
--
--

-- A3. Derive the formula for the OFFSET of page p with page size s.
-- Your answer:
--
--

-- A4. Explain DISTINCT with one and with two columns.
-- Your answer:
--
--

-- A5. How do PostgreSQL and SQLite differ in placing NULLs when sorting?
-- Your answer:
--
--

-- A6. Write the logical order of clauses covered so far.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Show products from most to least expensive.
-- Your SQL:



-- B2. Show customers sorted by city, then by name.
-- Your SQL:



-- B3. Show the top 3 orders by total.
-- Your SQL:



-- B4. Show orders 5 to 8 when sorted by date (LIMIT and OFFSET).
-- Your SQL:



-- B5. List the distinct order statuses.
-- Your SQL:



-- B6. Count the distinct product categories.
-- Your SQL:



-- B7. Show employees sorted by department with employees who have no
-- department first.
-- Your SQL:



-- B8. Show the 3 lowest-paid employees using FETCH FIRST.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write a 'leaderboard' query that shows the top 3 employees by total
-- value of orders they handled (join employees and orders, group, sort,
-- limit), and a second query that shows page 2 (3 per page) of the same
-- leaderboard.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
