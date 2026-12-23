-- ==========================================================================
--  Unit 4.9 — SELECT and WHERE
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Select specific and calculated columns with aliases
--   • Filter rows with comparison operators
--   • Combine conditions with AND, OR, NOT, BETWEEN, IN
--   • Use LIKE patterns and IS NULL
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

-- A1. Choosing columns
-- --------------------
-- Select only what you need; AS names calculated columns.

SELECT name, salary, salary * 12 AS annual_pay FROM employees;
-- Result:
--      name  | salary | annual_pay
--   ---------+--------+------------
--    Asha    |  72000 |     864000
--    Ravi    |  48000 |     576000
--    Divya   |  61000 |     732000
--    Kavin   |  36000 |     432000
--    Meena   |  40000 |     480000
--    Arun    |  45000 |     540000
--    Priya   |  46000 |     552000
--    Karthik |  70000 |     840000
--   (8 rows)

-- A2. Comparison operators
-- ------------------------
-- =, <>, >, <, >=, <=

SELECT name, salary FROM employees WHERE salary >= 50000;
-- Result:
--      name  | salary
--   ---------+--------
--    Asha    |  72000
--    Divya   |  61000
--    Karthik |  70000
--   (3 rows)

SELECT name, city FROM employees WHERE city <> 'Chennai';
-- Result:
--      name  |    city   
--   ---------+------------
--    Ravi    | Madurai   
--    Kavin   | Salem     
--    Meena   | Madurai   
--    Arun    | Coimbatore
--    Karthik | Salem     
--   (5 rows)

-- A3. AND, OR and brackets
-- ------------------------
-- AND is evaluated before OR — brackets make intent clear.

SELECT name, city, salary FROM employees WHERE (city = 'Chennai' OR city = 'Madurai') AND salary > 45000;
-- Result:
--     name |   city  | salary
--   -------+---------+--------
--    Asha  | Chennai |  72000
--    Ravi  | Madurai |  48000
--    Divya | Chennai |  61000
--    Priya | Chennai |  46000
--   (4 rows)

-- A4. BETWEEN and IN
-- ------------------
-- Inclusive ranges and lists.

SELECT order_id, order_date, total FROM orders WHERE order_date BETWEEN '2026-06-01' AND '2026-06-10';
-- Result:
--    order_id | order_date |  total 
--   ----------+------------+---------
--         102 | 2026-06-01 |  640.00
--         103 | 2026-06-03 | 3890.00
--         104 | 2026-06-05 |  720.00
--         105 | 2026-06-07 |  150.00
--         106 | 2026-06-10 | 2100.00
--   (5 rows)

SELECT name, city FROM employees WHERE city IN ('Salem', 'Coimbatore');
-- Result:
--      name  |    city   
--   ---------+------------
--    Kavin   | Salem     
--    Arun    | Coimbatore
--    Karthik | Salem     
--   (3 rows)

-- A5. LIKE and ILIKE
-- ------------------
-- % = any characters, _ = exactly one. ILIKE ignores case (PostgreSQL).

SELECT name FROM employees WHERE name LIKE 'A%';
-- Result:
--    name
--   ------
--    Asha
--    Arun
--   (2 rows)

SELECT name FROM employees WHERE name LIKE '_a%';
-- Result:
--      name 
--   ---------
--    Ravi   
--    Kavin  
--    Karthik
--   (3 rows)

SELECT name FROM employees WHERE name ILIKE 'k%';
-- Result:
--      name 
--   ---------
--    Kavin  
--    Karthik
--   (2 rows)

-- A6. IS NULL
-- -----------
-- = NULL never matches; use IS NULL.

SELECT name FROM employees WHERE dept_id = NULL;
-- Result:
--    name
--   ------
--   (0 rows)

SELECT name FROM employees WHERE dept_id IS NULL;
-- Result:
--     name
--   -------
--    Meena
--   (1 row)

SELECT name FROM customers WHERE phone IS NOT NULL;
-- Result:
--         name    
--   ---------------
--    Asha Traders 
--    Divya Mart   
--    Kumar & Sons 
--    New Age Books
--   (4 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Employees earning between 40,000 and 60,000.
-- Solution:
SELECT name, salary FROM employees WHERE salary BETWEEN 40000 AND 60000;
-- Result:
--     name | salary
--   -------+--------
--    Ravi  |  48000
--    Meena |  40000
--    Arun  |  45000
--    Priya |  46000
--   (4 rows)

-- Exercise 2
-- Employees in Chennai, Salem or Trichy using IN.
-- Solution:
SELECT name, city FROM employees WHERE city IN ('Chennai', 'Salem', 'Trichy');
-- Result:
--      name  |   city 
--   ---------+---------
--    Asha    | Chennai
--    Divya   | Chennai
--    Kavin   | Salem  
--    Priya   | Chennai
--    Karthik | Salem  
--   (5 rows)

-- Exercise 3
-- Customers whose email ends with '.in' and who have a phone number.
-- Solution:
SELECT name, email FROM customers WHERE email LIKE '%.in' AND phone IS NOT NULL;
-- Result:
--         name     |      email     
--   ---------------+-----------------
--    Asha Traders  | asha@traders.in
--    Divya Mart    | divya@mart.in  
--    Kumar & Sons  | kumar@sons.in  
--    New Age Books | books@newage.in
--   (4 rows)

-- Exercise 4
-- Employees hired before 2021.
-- Solution:
SELECT name, hire_date FROM employees WHERE hire_date < '2021-01-01';
-- Result:
--      name  | hire_date 
--   ---------+------------
--    Asha    | 2019-04-01
--    Divya   | 2020-01-10
--    Karthik | 2018-09-12
--   (3 rows)

-- Exercise 5
-- Products with price plus 18% GST as price_with_gst.
-- Solution:
SELECT name, price, ROUND(price * 1.18, 2) AS price_with_gst FROM products;
-- Result:
--       name    | price  | price_with_gst
--   ------------+--------+----------------
--    Blue pen   |  12.00 |          14.16
--    Notebook   |  45.00 |          53.10
--    School bag | 699.00 |         824.82
--    Calculator | 520.00 |         613.60
--    Desk lamp  | 899.00 |        1060.82
--   (5 rows)

-- Exercise 6
-- Department 2 staff earning over 45,000, or anyone in department 3.
-- Solution:
SELECT name, dept_id, salary FROM employees WHERE (dept_id = 2 AND salary > 45000) OR dept_id = 3;
-- Result:
--      name  | dept_id | salary
--   ---------+---------+--------
--    Ravi    |       2 |  48000
--    Kavin   |       3 |  36000
--    Priya   |       2 |  46000
--    Karthik |       3 |  70000
--   (4 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Which clause filters rows?
-- Answer: WHERE.
--
-- Q2. Is BETWEEN inclusive?
-- Answer: Yes — both ends are included.
--
-- Q3. Pattern for names ending in 'a'?
-- Answer: LIKE '%a'
--
-- Q4. Why does = NULL return nothing?
-- Answer: Comparisons with NULL are unknown, never true; use IS NULL.
--
-- Q5. Can a SELECT alias be used in WHERE?
-- Answer: No — WHERE runs before SELECT.
--
-- ==========================================================================
--  SUMMARY
--   • SELECT chooses columns; WHERE chooses rows.
--   • Use AS for aliases and calculations.
--   • AND/OR/NOT, BETWEEN, IN and LIKE build conditions.
--   • Use IS NULL / IS NOT NULL for missing values.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
