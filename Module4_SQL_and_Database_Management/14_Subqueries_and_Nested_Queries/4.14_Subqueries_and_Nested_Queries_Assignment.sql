-- ==========================================================================
--  Unit 4.14 — Subqueries and Nested Queries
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

-- A1. What is a subquery? Where can it appear in a statement?
-- Your answer:
--
--

-- A2. Differentiate scalar, list and table subqueries.
-- Your answer:
--
--

-- A3. Explain EXISTS and NOT EXISTS with an example.
-- Your answer:
--
--

-- A4. What is a correlated subquery? Give an example.
-- Your answer:
--
--

-- A5. Explain the NOT IN + NULL problem and its fix.
-- Your answer:
--
--

-- A6. Compare a derived table and a CTE.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. List products priced above the average product price.
-- Your SQL:



-- B2. List customers who placed an order worth more than 3,000 (use IN).
-- Your SQL:



-- B3. List departments that have at least one employee earning over 60,000
-- (use EXISTS).
-- Your SQL:



-- B4. List employees who have never handled an order.
-- Your SQL:



-- B5. Show each employee with the difference between their salary and the
-- company average.
-- Your SQL:



-- B6. List employees earning the maximum salary in their own department
-- (correlated subquery).
-- Your SQL:



-- B7. Using a derived table, list cities whose average salary is above
-- 50,000.
-- Your SQL:



-- B8. Rewrite the previous query using WITH.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Using one or more CTEs, produce a customer ranking: name, number of
-- orders, total spent (0 if none), and a label 'Top' if their spending is
-- above the average of customers who ordered, otherwise 'Regular'. Include
-- customers with no orders.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
