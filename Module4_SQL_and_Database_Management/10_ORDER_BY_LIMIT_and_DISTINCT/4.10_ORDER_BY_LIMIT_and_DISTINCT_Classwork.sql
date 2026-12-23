-- ==========================================================================
--  Unit 4.10 — ORDER BY, LIMIT and DISTINCT
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Sort results ascending, descending and by several columns
--   • Return top-N rows with LIMIT
--   • Paginate with OFFSET
--   • Remove duplicates with DISTINCT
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

-- A1. Sorting
-- -----------
-- ASC is the default; DESC reverses.

SELECT name, salary FROM employees ORDER BY salary DESC;
-- Result:
--      name  | salary
--   ---------+--------
--    Asha    |  72000
--    Karthik |  70000
--    Divya   |  61000
--    Ravi    |  48000
--    Priya   |  46000
--    Arun    |  45000
--    Meena   |  40000
--    Kavin   |  36000
--   (8 rows)

SELECT name, city, salary FROM employees ORDER BY city, salary DESC;
-- Result:
--      name  |    city    | salary
--   ---------+------------+--------
--    Asha    | Chennai    |  72000
--    Divya   | Chennai    |  61000
--    Priya   | Chennai    |  46000
--    Arun    | Coimbatore |  45000
--    Ravi    | Madurai    |  48000
--    Meena   | Madurai    |  40000
--    Karthik | Salem      |  70000
--    Kavin   | Salem      |  36000
--   (8 rows)

-- A2. Top N
-- ---------
-- Sort, then LIMIT.

SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;
-- Result:
--      name  | salary
--   ---------+--------
--    Asha    |  72000
--    Karthik |  70000
--    Divya   |  61000
--   (3 rows)

-- A3. Pagination with OFFSET
-- --------------------------
-- Page p of size s → LIMIT s OFFSET (p − 1) × s.

SELECT order_id, total FROM orders ORDER BY order_id LIMIT 4 OFFSET 0;
-- Result:
--    order_id |  total 
--   ----------+---------
--         101 | 1250.00
--         102 |  640.00
--         103 | 3890.00
--         104 |  720.00
--   (4 rows)

SELECT order_id, total FROM orders ORDER BY order_id LIMIT 4 OFFSET 4;
-- Result:
--    order_id |  total 
--   ----------+---------
--         105 |  150.00
--         106 | 2100.00
--         107 | 5600.00
--         108 |  980.00
--   (4 rows)

SELECT order_id, total FROM orders ORDER BY order_id LIMIT 4 OFFSET 8;
-- Result:
--    order_id |  total 
--   ----------+---------
--         109 | 4300.00
--         110 |  275.00
--   (2 rows)

-- A4. DISTINCT
-- ------------
-- Each different value once.

SELECT DISTINCT city FROM employees ORDER BY city;
-- Result:
--       city   
--   ------------
--    Chennai   
--    Coimbatore
--    Madurai   
--    Salem     
--   (4 rows)

SELECT COUNT(DISTINCT city) AS cities FROM employees;
-- Result:
--    cities
--   --------
--         4
--   (1 row)

-- A5. NULLs in sorting
-- --------------------
-- PostgreSQL puts NULLs last in ascending order; NULLS FIRST changes that.

SELECT name, dept_id FROM employees ORDER BY dept_id;
-- Result:
--      name  | dept_id
--   ---------+---------
--    Arun    |       1
--    Divya   |       1
--    Asha    |       1
--    Priya   |       2
--    Ravi    |       2
--    Karthik |       3
--    Kavin   |       3
--    Meena   |    NULL
--   (8 rows)

SELECT name, dept_id FROM employees ORDER BY dept_id NULLS FIRST;
-- Result:
--      name  | dept_id
--   ---------+---------
--    Meena   |    NULL
--    Divya   |       1
--    Asha    |       1
--    Arun    |       1
--    Ravi    |       2
--    Priya   |       2
--    Karthik |       3
--    Kavin   |       3
--   (8 rows)

-- A6. FETCH FIRST (standard SQL)
-- ------------------------------
-- FETCH FIRST n ROWS ONLY is the SQL-standard spelling of LIMIT.

SELECT name, salary FROM employees ORDER BY salary FETCH FIRST 2 ROWS ONLY;
-- Result:
--     name | salary
--   -------+--------
--    Kavin |  36000
--    Meena |  40000
--   (2 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- The 5 most recent orders.
-- Solution:
SELECT order_id, order_date, total FROM orders ORDER BY order_date DESC LIMIT 5;
-- Result:
--    order_id | order_date |  total 
--   ----------+------------+---------
--         110 | 2026-06-20 |  275.00
--         109 | 2026-06-18 | 4300.00
--         108 | 2026-06-14 |  980.00
--         107 | 2026-06-12 | 5600.00
--         106 | 2026-06-10 | 2100.00
--   (5 rows)

-- Exercise 2
-- Page 2 of customers, 3 per page, sorted by name.
-- Solution:
SELECT name FROM customers ORDER BY name LIMIT 3 OFFSET 3;
-- Result:
--          name      
--   ------------------
--    Lakshmi Textiles
--    New Age Books   
--    Ravi Stores     
--   (3 rows)

-- Exercise 3
-- Each distinct customer city once.
-- Solution:
SELECT DISTINCT city FROM customers ORDER BY city;
-- Result:
--       city   
--   ------------
--    Chennai   
--    Coimbatore
--    Madurai   
--    Salem     
--    Trichy    
--   (5 rows)

-- Exercise 4
-- The second-highest salary.
-- Solution:
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;
-- Result:
--      name  | salary
--   ---------+--------
--    Karthik |  70000
--   (1 row)

-- Exercise 5
-- The three cheapest products.
-- Solution:
SELECT name, price FROM products ORDER BY price LIMIT 3;
-- Result:
--       name    | price 
--   ------------+--------
--    Blue pen   |  12.00
--    Notebook   |  45.00
--    Calculator | 520.00
--   (3 rows)

-- Exercise 6
-- The most recently hired employee.
-- Solution:
SELECT name, hire_date FROM employees ORDER BY hire_date DESC LIMIT 1;
-- Result:
--    name | hire_date 
--   ------+------------
--    Arun | 2024-02-05
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Default sort direction?
-- Answer: ASC (ascending).
--
-- Q2. Why use ORDER BY with LIMIT?
-- Answer: Otherwise which rows you get is not guaranteed.
--
-- Q3. OFFSET for page 3 with 10 per page?
-- Answer: 20.
--
-- Q4. What does DISTINCT apply to with two columns?
-- Answer: The combination of both columns.
--
-- Q5. Can ORDER BY use a SELECT alias?
-- Answer: Yes — ORDER BY runs after SELECT.
--
-- ==========================================================================
--  SUMMARY
--   • ORDER BY sorts; add more columns for tie-breaks.
--   • LIMIT returns the first n rows; OFFSET skips rows.
--   • DISTINCT removes duplicate rows.
--   • Control NULL placement with NULLS FIRST / LAST.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
