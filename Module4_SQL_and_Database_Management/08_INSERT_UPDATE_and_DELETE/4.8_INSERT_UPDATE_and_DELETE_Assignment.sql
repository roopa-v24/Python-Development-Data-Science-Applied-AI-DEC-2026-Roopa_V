-- ==========================================================================
--  Unit 4.8 — INSERT, UPDATE and DELETE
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

-- A1. Explain INSERT, UPDATE and DELETE with syntax and examples.
-- Your answer:
--
--

-- A2. Why is the WHERE clause critical in UPDATE and DELETE?
-- Your answer:
--
--

-- A3. What is INSERT … SELECT? Give a use case.
-- Your answer:
--
--

-- A4. What is an upsert? Write one for a products table.
-- Your answer:
--
--

-- A5. Differentiate DELETE and TRUNCATE.
-- Your answer:
--
--

-- A6. Describe a safe routine for running data changes on a live database.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Insert two new departments and three new employees who belong to
-- them.
-- Your SQL:



-- B2. Increase the price of every Electronics product by 8% and show the
-- new prices with RETURNING.
-- Your SQL:



-- B3. Set the phone of every customer with no phone to 'not given'.
-- Your SQL:



-- B4. Delete all orders placed before 2026-06-01.
-- Your SQL:



-- B5. Copy all Chennai customers into a new table chennai_customers using
-- CREATE TABLE … AS SELECT or INSERT … SELECT.
-- Your SQL:



-- B6. Insert a department and show its new id with RETURNING.
-- Your SQL:



-- B7. Write an upsert that inserts a customer, or updates the city if the
-- email already exists.
-- Your SQL:



-- B8. Inside a transaction, run an UPDATE without WHERE, show the damage,
-- ROLLBACK and prove the data is restored.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write a script that gives a 10% raise to department 2 inside a
-- transaction, then checks the new total payroll of that department with a
-- SELECT. If it is above 105,000, ROLLBACK, otherwise COMMIT. Show the
-- payroll before and after, and explain your decision in comments.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
