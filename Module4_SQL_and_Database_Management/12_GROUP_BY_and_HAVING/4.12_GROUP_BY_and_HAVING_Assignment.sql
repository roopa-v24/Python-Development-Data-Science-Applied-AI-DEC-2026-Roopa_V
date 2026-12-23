-- ==========================================================================
--  Unit 4.12 — GROUP BY and HAVING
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

-- A1. Explain how GROUP BY works with an example.
-- Your answer:
--
--

-- A2. Differentiate WHERE and HAVING with examples.
-- Your answer:
--
--

-- A3. Write the logical order of a full SELECT statement.
-- Your answer:
--
--

-- A4. Why must non-aggregated SELECT columns appear in GROUP BY?
-- Your answer:
--
--

-- A5. Explain grouping by multiple columns.
-- Your answer:
--
--

-- A6. Give three business reports that need GROUP BY.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Show headcount and total salary per department.
-- Your SQL:



-- B2. Show the average product price per category.
-- Your SQL:



-- B3. Show the number of orders handled by each employee (emp_id).
-- Your SQL:



-- B4. Show total revenue per status, highest first.
-- Your SQL:



-- B5. Show cities with more than one customer.
-- Your SQL:



-- B6. Show employees (emp_id) who handled orders worth more than 5,000 in
-- total.
-- Your SQL:



-- B7. Show the number of distinct products in each order.
-- Your SQL:



-- B8. Show revenue per month for delivered orders only.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Department report: for each dept_id show headcount, payroll, average
-- salary (rounded), highest salary and the number of employees earning
-- above 50,000 (COUNT(*) FILTER). Show only departments with at least 2
-- staff, sorted by payroll.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
