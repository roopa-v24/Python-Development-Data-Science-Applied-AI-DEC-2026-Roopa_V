-- ==========================================================================
--  Unit 4.11 — Aggregate Functions – COUNT, SUM, AVG, MIN and MAX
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

-- A1. Explain the five aggregate functions with examples.
-- Your answer:
--
--

-- A2. Differentiate COUNT(*), COUNT(column) and COUNT(DISTINCT column).
-- Your answer:
--
--

-- A3. How do aggregate functions treat NULL values?
-- Your answer:
--
--

-- A4. What is the purpose of COALESCE with aggregates?
-- Your answer:
--
--

-- A5. Why can't you select a plain column alongside an aggregate without
-- GROUP BY?
-- Your answer:
--
--

-- A6. Write three business questions that aggregates can answer.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Count all orders and the delivered orders (two queries or one with
-- FILTER).
-- Your SQL:



-- B2. Find the total revenue from delivered orders.
-- Your SQL:



-- B3. Find the average order value of all orders, rounded to 2 decimals.
-- Your SQL:



-- B4. Find the largest single order total.
-- Your SQL:



-- B5. Find the total quantity of product 2 (Notebook) sold.
-- Your SQL:



-- B6. Count employees who have a manager.
-- Your SQL:



-- B7. Show the sum of totals for status 'returned', returning 0 instead of
-- NULL.
-- Your SQL:



-- B8. Explain (as a comment) why COUNT(*) and COUNT(dept_id) differ for
-- employees, and show both.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write one query that returns a single-row dashboard: number of
-- customers, number of orders, delivered revenue, average delivered order
-- value (2 decimals), and number of distinct products ever sold (use scalar
-- subqueries).
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
