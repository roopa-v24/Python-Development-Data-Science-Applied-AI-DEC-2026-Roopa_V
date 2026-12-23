-- ==========================================================================
--  Unit 4.9 — SELECT and WHERE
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

-- A1. Explain the structure of a SELECT statement.
-- Your answer:
--
--

-- A2. List six comparison operators with examples.
-- Your answer:
--
--

-- A3. Explain operator precedence of AND and OR with an example.
-- Your answer:
--
--

-- A4. Explain the wildcards % and _ in LIKE with four examples.
-- Your answer:
--
--

-- A5. Why must NULL be tested with IS NULL?
-- Your answer:
--
--

-- A6. Explain the logical order FROM → WHERE → SELECT.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Show all customers from Chennai.
-- Your SQL:



-- B2. Show products priced above 100 with their category.
-- Your SQL:



-- B3. Show orders placed in June 2026.
-- Your SQL:



-- B4. Show employees whose name has exactly four letters (use _).
-- Your SQL:



-- B5. Show orders that are not delivered, written in two different ways.
-- Your SQL:



-- B6. Show employees with no department.
-- Your SQL:



-- B7. Show customers whose name contains 'mart' in any letter case (ILIKE).
-- Your SQL:



-- B8. Show each employee's name and monthly salary in thousands rounded to
-- one decimal as salary_k.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write one query that finds 'priority follow-ups': orders that are
-- pending or shipped, worth at least 700, placed between 2026-06-01 and
-- 2026-06-20, whose customer has a phone number (use a subquery or IN on
-- customers). Show order id, total, status and date, newest first.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
