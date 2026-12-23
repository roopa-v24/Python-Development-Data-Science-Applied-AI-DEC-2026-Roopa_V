-- ==========================================================================
--  Unit 4.15 — SQL Functions and CASE Statements
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Use text, number and date functions
--   • Handle NULLs with COALESCE and NULLIF
--   • Write CASE expressions for labels and custom sorting
--   • Use CASE inside aggregates for pivot-style reports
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

-- A1. Text functions
-- ------------------
-- Applied row by row.

SELECT name, UPPER(name) AS upper_name, LENGTH(name) AS len, LEFT(city, 3) AS city3, INITCAP(LOWER(city)) AS city_nice FROM employees ORDER BY emp_id LIMIT 4;
-- Result:
--     name | upper_name | len | city3 | city_nice
--   -------+------------+-----+-------+-----------
--    Asha  | ASHA       |   4 | Che   | Chennai  
--    Ravi  | RAVI       |   4 | Mad   | Madurai  
--    Divya | DIVYA      |   5 | Che   | Chennai  
--    Kavin | KAVIN      |   5 | Sal   | Salem    
--   (4 rows)

SELECT name, SPLIT_PART(email, '@', 1) AS username, POSITION('@' IN email) AS at_pos, REPLACE(email, '.in', '.co.in') AS new_email FROM customers;
-- Result:
--          name       | username | at_pos |     new_email     
--   ------------------+----------+--------+--------------------
--    Asha Traders     | asha     |      5 | asha@traders.co.in
--    Ravi Stores      | ravi     |      5 | ravi@stores.co.in 
--    Divya Mart       | divya    |      6 | divya@mart.co.in  
--    Kumar & Sons     | kumar    |      6 | kumar@sons.co.in  
--    Lakshmi Textiles | lakshmi  |      8 | lakshmi@tex.co.in 
--    New Age Books    | books    |      6 | books@newage.co.in
--   (6 rows)

-- A2. Joining text
-- ----------------
-- || or CONCAT (CONCAT ignores NULLs).

SELECT name || ' (' || city || ')' AS label, CONCAT(name, ' - ', phone) AS with_phone FROM customers LIMIT 3;
-- Result:
--             label          |         with_phone       
--   -------------------------+---------------------------
--    Asha Traders (Chennai)  | Asha Traders - 9876543210
--    Ravi Stores (Madurai)   | Ravi Stores -            
--    Divya Mart (Coimbatore) | Divya Mart - 9123456780  
--   (3 rows)

-- A3. Numbers and casting
-- -----------------------
-- Integer ÷ integer truncates — make one side decimal.

SELECT 7 / 2 AS int_div, 7 / 2.0 AS decimal_div, 7::numeric / 2 AS cast_div, ROUND(2 / 3.0, 3) AS rounded, ABS(-15) AS absolute, CEIL(4.2) AS ceiling, FLOOR(4.8) AS floor;
-- Result:
--    int_div |    decimal_div     |      cast_div      | rounded | absolute | ceiling | floor
--   ---------+--------------------+--------------------+---------+----------+---------+-------
--          3 | 3.5000000000000000 | 3.5000000000000000 |   0.667 |       15 |       5 |     4
--   (1 row)

-- A4. Date functions
-- ------------------
-- EXTRACT, date arithmetic, AGE and TO_CHAR.

SELECT order_id, order_date, EXTRACT(YEAR FROM order_date) AS year, TO_CHAR(order_date, 'DD Mon YYYY') AS pretty, order_date + 7 AS due_date FROM orders ORDER BY order_id LIMIT 4;
-- Result:
--    order_id | order_date | year |    pretty   |  due_date 
--   ----------+------------+------+-------------+------------
--         101 | 2026-05-28 | 2026 | 28 May 2026 | 2026-06-04
--         102 | 2026-06-01 | 2026 | 01 Jun 2026 | 2026-06-08
--         103 | 2026-06-03 | 2026 | 03 Jun 2026 | 2026-06-10
--         104 | 2026-06-05 | 2026 | 05 Jun 2026 | 2026-06-12
--   (4 rows)

SELECT name, hire_date, DATE_PART('year', AGE(DATE '2026-06-30', hire_date)) AS years_service FROM employees ORDER BY hire_date;
-- Result:
--      name  | hire_date  | years_service
--   ---------+------------+---------------
--    Karthik | 2018-09-12 |           7.0
--    Asha    | 2019-04-01 |           7.0
--    Divya   | 2020-01-10 |           6.0
--    Ravi    | 2021-07-15 |           4.0
--    Priya   | 2022-06-30 |           4.0
--    Meena   | 2022-11-20 |           3.0
--    Kavin   | 2023-03-01 |           3.0
--    Arun    | 2024-02-05 |           2.0
--   (8 rows)

-- A5. COALESCE and NULLIF
-- -----------------------
-- Fill NULLs; avoid dividing by zero.

SELECT name, COALESCE(phone, 'not given') AS phone FROM customers;
-- Result:
--          name       |   phone   
--   ------------------+------------
--    Asha Traders     | 9876543210
--    Ravi Stores      | not given 
--    Divya Mart       | 9123456780
--    Kumar & Sons     | 9988776655
--    Lakshmi Textiles | not given 
--    New Age Books    | 9090909090
--   (6 rows)

SELECT 100 / NULLIF(0, 0) AS safe_division;
-- Result:
--    safe_division
--   ---------------
--    NULL         
--   (1 row)

-- A6. CASE for labels
-- -------------------
-- The first true condition wins.

SELECT name, salary,
       CASE WHEN salary >= 65000 THEN 'Band A'
            WHEN salary >= 50000 THEN 'Band B'
            WHEN salary >= 40000 THEN 'Band C'
            ELSE 'Band D' END AS pay_band
FROM employees ORDER BY salary DESC;
-- Result:
--      name  | salary | pay_band
--   ---------+--------+----------
--    Asha    |  72000 | Band A  
--    Karthik |  70000 | Band A  
--    Divya   |  61000 | Band B  
--    Ravi    |  48000 | Band C  
--    Priya   |  46000 | Band C  
--    Arun    |  45000 | Band C  
--    Meena   |  40000 | Band C  
--    Kavin   |  36000 | Band D  
--   (8 rows)

-- A7. CASE inside aggregates (and FILTER)
-- ---------------------------------------
-- Pivot-style counts in one row.

SELECT COUNT(*) AS all_orders,
       SUM(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered,
       COUNT(*) FILTER (WHERE status = 'shipped') AS shipped,
       SUM(CASE WHEN status = 'delivered' THEN total ELSE 0 END) AS revenue
FROM orders;
-- Result:
--    all_orders | delivered | shipped | revenue 
--   ------------+-----------+---------+----------
--            10 |         6 |       2 | 17780.00
--   (1 row)

-- A8. CASE in ORDER BY
-- --------------------
-- A custom sort order.

SELECT order_id, status FROM orders ORDER BY CASE status WHEN 'pending' THEN 1 WHEN 'shipped' THEN 2 WHEN 'delivered' THEN 3 ELSE 4 END, order_id;
-- Result:
--    order_id |   status 
--   ----------+-----------
--         108 | pending  
--         104 | shipped  
--         110 | shipped  
--         101 | delivered
--         102 | delivered
--         103 | delivered
--         106 | delivered
--         107 | delivered
--         109 | delivered
--         105 | cancelled
--   (10 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Employee names in upper case with their length.
-- Solution:
SELECT UPPER(name) AS name, LENGTH(name) AS letters FROM employees ORDER BY emp_id;
-- Result:
--      name  | letters
--   ---------+---------
--    ASHA    |       4
--    RAVI    |       4
--    DIVYA   |       5
--    KAVIN   |       5
--    MEENA   |       5
--    ARUN    |       4
--    PRIYA   |       5
--    KARTHIK |       7
--   (8 rows)

-- Exercise 2
-- Each order's month name (e.g. June).
-- Solution:
SELECT order_id, TRIM(TO_CHAR(order_date, 'Month')) AS month FROM orders ORDER BY order_id LIMIT 3;
-- Result:
--    order_id | month
--   ----------+-------
--         101 | May  
--         102 | June 
--         103 | June 
--   (3 rows)

-- Exercise 3
-- Label employees Senior (≥ 60,000), Mid (≥ 45,000) or Junior.
-- Solution:
SELECT name, salary, CASE WHEN salary >= 60000 THEN 'Senior' WHEN salary >= 45000 THEN 'Mid' ELSE 'Junior' END AS level FROM employees ORDER BY salary DESC;
-- Result:
--      name  | salary | level 
--   ---------+--------+--------
--    Asha    |  72000 | Senior
--    Karthik |  70000 | Senior
--    Divya   |  61000 | Senior
--    Ravi    |  48000 | Mid   
--    Priya   |  46000 | Mid   
--    Arun    |  45000 | Mid   
--    Meena   |  40000 | Junior
--    Kavin   |  36000 | Junior
--   (8 rows)

-- Exercise 4
-- Products per price band: Budget (< 50), Mid (50–599), Premium (≥ 600).
-- Solution:
SELECT CASE WHEN price < 50 THEN 'Budget' WHEN price < 600 THEN 'Mid' ELSE 'Premium' END AS band, COUNT(*) AS products FROM products GROUP BY band ORDER BY band;
-- Result:
--      band  | products
--   ---------+----------
--    Budget  |        2
--    Mid     |        1
--    Premium |        2
--   (3 rows)

-- Exercise 5
-- Average value per item for each order, safely (NULLIF).
-- Solution:
SELECT o.order_id, o.total, COUNT(i.product_id) AS items, ROUND(o.total / NULLIF(COUNT(i.product_id), 0), 2) AS per_item FROM orders o LEFT JOIN order_items i ON i.order_id = o.order_id GROUP BY o.order_id ORDER BY o.order_id;
-- Result:
--    order_id |  total  | items | per_item
--   ----------+---------+-------+----------
--         101 | 1250.00 |     2 |   625.00
--         102 |  640.00 |     1 |   640.00
--         103 | 3890.00 |     2 |  1945.00
--         104 |  720.00 |     2 |   360.00
--         105 |  150.00 |     1 |   150.00
--         106 | 2100.00 |     1 |  2100.00
--         107 | 5600.00 |     1 |  5600.00
--         108 |  980.00 |     2 |   490.00
--         109 | 4300.00 |     1 |  4300.00
--         110 |  275.00 |     2 |   137.50
--   (10 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What does COALESCE(a, b) return?
-- Answer: The first non-NULL of a and b.
--
-- Q2. What is 9 / 2 in SQL?
-- Answer: 4 — integer division. Use 9 / 2.0 for 4.5.
--
-- Q3. How does CASE choose a value?
-- Answer: It checks conditions top to bottom and returns the first match;
-- ELSE otherwise.
--
-- Q4. SQLite function for the year of a date?
-- Answer: strftime('%Y', date) (PostgreSQL: EXTRACT(YEAR FROM date)).
--
-- Q5. What does NULLIF(x, 0) do?
-- Answer: Returns NULL when x is 0, avoiding divide-by-zero errors.
--
-- ==========================================================================
--  SUMMARY
--   • Text: UPPER, LOWER, LENGTH, SUBSTR, TRIM, REPLACE, ||.
--   • Numbers: ROUND, ABS, CAST; beware integer division.
--   • Dates: strftime/date (SQLite), EXTRACT/INTERVAL (PostgreSQL).
--   • CASE adds if-then-else logic anywhere in a query.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
