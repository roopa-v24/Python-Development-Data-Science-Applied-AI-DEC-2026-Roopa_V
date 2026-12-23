-- ==========================================================================
--  Unit 4.11 — Aggregate Functions – COUNT, SUM, AVG, MIN and MAX
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Summarise data with the five aggregate functions
--   • Distinguish COUNT(*), COUNT(col) and COUNT(DISTINCT)
--   • Combine aggregates with WHERE
--   • Handle NULLs with COALESCE
--
--  How to use this file
--   1. Run 00_company_database_postgresql.sql first (it resets the sample data).
--   2. Open this file in pgAdmin's Query Tool (or psql).
--   3. Highlight ONE statement at a time and press F5 / Execute.
--      Compare your output with the '-- Result:' lines below it.
--   4. Statements marked 'Expected error' are meant to fail — read the message.
--   5. In Part B, try each exercise yourself before reading the solution.
--   Note: results were produced on PostgreSQL 16. Version numbers, dates,
--   sizes and ids created during your own experiments may differ slightly.
-- ==========================================================================

-- ==========================================================================
--  PART A — GUIDED EXAMPLES
-- ==========================================================================

-- A1. The five aggregates
-- -----------------------
-- These match the numbers on the slides.

SELECT COUNT(*) AS staff, SUM(salary) AS payroll, ROUND(AVG(salary)) AS average, MIN(salary) AS lowest, MAX(salary) AS highest FROM employees;
-- Result:
--    staff | payroll | average | lowest | highest
--   -------+---------+---------+--------+---------
--        8 |  418000 |   52250 |  36000 |   72000
--   (1 row)

-- A2. Three ways to count
-- -----------------------
-- COUNT(*) counts rows; COUNT(col) skips NULLs; COUNT(DISTINCT col) counts
-- unique values.

SELECT COUNT(*) AS all_rows, COUNT(dept_id) AS with_dept, COUNT(DISTINCT city) AS cities FROM employees;
-- Result:
--    all_rows | with_dept | cities
--   ----------+-----------+--------
--           8 |         7 |      4
--   (1 row)

-- A3. Aggregates with WHERE
-- -------------------------
-- WHERE filters first; then the aggregate summarises.

SELECT COUNT(*) AS orders, SUM(total) AS revenue, ROUND(AVG(total), 2) AS avg_order FROM orders WHERE status = 'delivered';
-- Result:
--    orders | revenue  | avg_order
--   --------+----------+-----------
--         6 | 17780.00 |   2963.33
--   (1 row)

-- A4. MIN and MAX on dates and text
-- ---------------------------------
-- Any sortable type works.

SELECT MIN(order_date) AS first_order, MAX(order_date) AS last_order FROM orders;
-- Result:
--    first_order | last_order
--   -------------+------------
--    2026-05-28  | 2026-06-20
--   (1 row)

SELECT MIN(name) AS first_alphabetically, MAX(name) AS last_alphabetically FROM customers;
-- Result:
--    first_alphabetically | last_alphabetically
--   ----------------------+---------------------
--    Asha Traders         | Ravi Stores        
--   (1 row)

-- A5. NULL handling
-- -----------------
-- SUM over zero rows is NULL; COALESCE turns it into 0.

SELECT SUM(total) AS raw_sum, COALESCE(SUM(total), 0) AS safe_sum FROM orders WHERE status = 'returned';
-- Result:
--    raw_sum | safe_sum
--   ---------+----------
--    NULL    |        0
--   (1 row)

-- A6. Mixing columns and aggregates
-- ---------------------------------
-- PostgreSQL refuses a plain column next to an aggregate without GROUP BY.

SELECT name, MAX(salary) FROM employees;
-- Expected error:
--   ERROR:  column "employees.name" must appear in the GROUP BY clause or be used in an aggregate function

SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1;
-- Result:
--    name | salary
--   ------+--------
--    Asha |  72000
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Highest and lowest salary in department 1.
-- Solution:
SELECT MAX(salary) AS highest, MIN(salary) AS lowest FROM employees WHERE dept_id = 1;
-- Result:
--    highest | lowest
--   ---------+--------
--      72000 |  45000
--   (1 row)

-- Exercise 2
-- Number of different customer cities.
-- Solution:
SELECT COUNT(DISTINCT city) AS cities FROM customers;
-- Result:
--    cities
--   --------
--         5
--   (1 row)

-- Exercise 3
-- Total units sold (order_items).
-- Solution:
SELECT SUM(qty) AS units_sold FROM order_items;
-- Result:
--    units_sold
--   ------------
--           121
--   (1 row)

-- Exercise 4
-- Average price of Stationery products, 2 decimals.
-- Solution:
SELECT ROUND(AVG(price), 2) AS avg_price FROM products WHERE category = 'Stationery';
-- Result:
--    avg_price
--   -----------
--        28.50
--   (1 row)

-- Exercise 5
-- Customers that have a phone number.
-- Solution:
SELECT COUNT(phone) AS with_phone FROM customers;
-- Result:
--    with_phone
--   ------------
--             4
--   (1 row)

-- Exercise 6
-- Earliest and latest hire dates.
-- Solution:
SELECT MIN(hire_date) AS first_hire, MAX(hire_date) AS last_hire FROM employees;
-- Result:
--    first_hire | last_hire 
--   ------------+------------
--    2018-09-12 | 2024-02-05
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. COUNT(*) vs COUNT(col)?
-- Answer: COUNT(*) counts all rows; COUNT(col) ignores NULLs in that
-- column.
--
-- Q2. Does AVG include NULLs?
-- Answer: No — NULLs are ignored.
--
-- Q3. What does SUM return for zero rows?
-- Answer: NULL (use COALESCE to get 0).
--
-- Q4. Can MIN/MAX work on dates?
-- Answer: Yes.
--
-- Q5. Why is SELECT name, MAX(salary) FROM employees a problem?
-- Answer: It mixes a per-row column with a single summary value; PostgreSQL
-- rejects it.
--
-- ==========================================================================
--  SUMMARY
--   • Aggregates turn many rows into one value.
--   • COUNT, SUM, AVG, MIN, MAX.
--   • WHERE filters before aggregation.
--   • Use ROUND and COALESCE for clean results.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
