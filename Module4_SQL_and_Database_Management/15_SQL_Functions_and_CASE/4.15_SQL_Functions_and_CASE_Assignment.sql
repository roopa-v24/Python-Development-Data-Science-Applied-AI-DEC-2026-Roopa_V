-- ==========================================================================
--  Unit 4.15 — SQL Functions and CASE Statements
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

-- A1. List six text functions with examples.
-- Your answer:
--
--

-- A2. Explain integer division in SQL and how to avoid it.
-- Your answer:
--
--

-- A3. Compare date functions in SQLite and PostgreSQL.
-- Your answer:
--
--

-- A4. Explain COALESCE and NULLIF with use cases.
-- Your answer:
--
--

-- A5. Explain the searched and simple forms of CASE.
-- Your answer:
--
--

-- A6. How can CASE be used inside aggregate functions?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Show each product name in lower case and its SKU without the '-01'
-- part (SPLIT_PART).
-- Your SQL:



-- B2. Show each employee's initial and city in upper case.
-- Your SQL:



-- B3. Show each employee's years of service as of 2026-06-30 using AGE.
-- Your SQL:



-- B4. Replace NULL phone numbers with 'NA'.
-- Your SQL:



-- B5. Label orders 'Large' (≥ 3000), 'Medium' (≥ 700) or 'Small'.
-- Your SQL:



-- B6. In one row, show the number of orders in each status using FILTER or
-- SUM(CASE …).
-- Your SQL:



-- B7. Sort employees so that department 1 comes first, then the others by
-- name.
-- Your SQL:



-- B8. Show each order's due date (7 days after the order date) and the days
-- remaining from 2026-06-15.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Customer health report: name, total spent, number of orders, days
-- since last order (relative to 2026-06-30), and a label 'Active' (≤ 15
-- days), 'At risk' (16–30 days) or 'Inactive' (> 30 days or never ordered).
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
