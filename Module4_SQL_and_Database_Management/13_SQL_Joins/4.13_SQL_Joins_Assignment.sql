-- ==========================================================================
--  Unit 4.13 — SQL Joins – INNER, LEFT, RIGHT and FULL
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

-- A1. Explain INNER, LEFT, RIGHT and FULL OUTER JOIN with diagrams or
-- tables.
-- Your answer:
--
--

-- A2. Why are joins needed in a normalized database?
-- Your answer:
--
--

-- A3. How can a RIGHT JOIN be rewritten as a LEFT JOIN?
-- Your answer:
--
--

-- A4. Explain how to find unmatched rows with a LEFT JOIN.
-- Your answer:
--
--

-- A5. What is a self join? Give a use case.
-- Your answer:
--
--

-- A6. What is a Cartesian product and how do you avoid it?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. List each employee with their department name (INNER JOIN).
-- Your SQL:



-- B2. List all employees, including those without a department.
-- Your SQL:



-- B3. List all departments, including those without employees.
-- Your SQL:



-- B4. Show every employee and department using FULL OUTER JOIN.
-- Your SQL:



-- B5. Find customers who have never placed an order.
-- Your SQL:



-- B6. Show each order with customer name, employee name and number of
-- items.
-- Your SQL:



-- B7. List each employee with their manager's name.
-- Your SQL:



-- B8. Show total revenue per product name from delivered orders only.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write an invoice for order 103: (1) a query listing each item with
-- product name, quantity, unit price and line total; (2) a query with the
-- customer name, order date, number of items and the sum of line totals;
-- (3) check that the sum equals orders.total and explain any difference in
-- comments.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
