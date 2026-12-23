-- ==========================================================================
--  Unit 4.16 — Views and Indexes
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Create, use and drop views
--   • Use views to simplify and secure data access
--   • Create indexes and see their effect with EXPLAIN QUERY PLAN
--   • Decide which columns to index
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

-- A1. Creating a view
-- -------------------
-- A saved query used like a table.

DROP VIEW IF EXISTS order_summary;
-- Result:
--   NOTICE:  view "order_summary" does not exist, skipping
--   DROP VIEW

CREATE VIEW order_summary AS
SELECT o.order_id, c.name AS customer, o.order_date, o.total, o.status
FROM orders o JOIN customers c ON c.customer_id = o.customer_id;
-- Result:
--   CREATE VIEW

SELECT * FROM order_summary ORDER BY order_id LIMIT 5;
-- Result:
--    order_id |   customer   | order_date |  total  |   status 
--   ----------+--------------+------------+---------+-----------
--         101 | Asha Traders | 2026-05-28 | 1250.00 | delivered
--         102 | Ravi Stores  | 2026-06-01 |  640.00 | delivered
--         103 | Asha Traders | 2026-06-03 | 3890.00 | delivered
--         104 | Divya Mart   | 2026-06-05 |  720.00 | shipped  
--         105 | Kumar & Sons | 2026-06-07 |  150.00 | cancelled
--   (5 rows)

-- A2. Querying a view
-- -------------------
-- Filter and group it like any table.

SELECT customer, SUM(total) AS spent FROM order_summary WHERE status = 'delivered' GROUP BY customer ORDER BY spent DESC;
-- Result:
--        customer     |  spent 
--   ------------------+---------
--    Asha Traders     | 7240.00
--    Lakshmi Textiles | 5600.00
--    Divya Mart       | 4300.00
--    Ravi Stores      |  640.00
--   (4 rows)

-- A3. Views always show current data
-- ----------------------------------
-- The view stores the query, not the rows.

UPDATE orders SET total = 9999 WHERE order_id = 110;
-- Result:
--   UPDATE 1

SELECT order_id, total FROM order_summary WHERE order_id = 110;
-- Result:
--    order_id |  total 
--   ----------+---------
--         110 | 9999.00
--   (1 row)

-- A4. CREATE OR REPLACE VIEW and a safe view
-- ------------------------------------------
-- Change a view in place; share data without salaries.

CREATE OR REPLACE VIEW public_staff AS SELECT name, city FROM employees;
-- Result:
--   CREATE VIEW

SELECT * FROM public_staff ORDER BY name LIMIT 4;
-- Result:
--      name  |    city   
--   ---------+------------
--    Arun    | Coimbatore
--    Asha    | Chennai   
--    Divya   | Chennai   
--    Karthik | Salem     
--   (4 rows)

-- A5. Indexes and query plans
-- ---------------------------
-- Build a 200,000-row table, then compare the plan before and after an
-- index. EXPLAIN (COSTS OFF) keeps the output short.

DROP TABLE IF EXISTS big;
-- Result:
--   NOTICE:  table "big" does not exist, skipping
--   DROP TABLE

CREATE TABLE big AS SELECT g AS id, 'C' || LPAD((g * 7919 % 100000)::text, 5, '0') AS code, (g % 1000) + 1 AS amount FROM generate_series(1, 200000) AS g;
-- Result:
--   SELECT 200000

ANALYZE big;
-- Result:
--   ANALYZE

EXPLAIN (COSTS OFF) SELECT * FROM big WHERE code = 'C04242';
-- Result:
--   Seq Scan on big
--     Filter: (code = 'C04242'::text)

CREATE INDEX idx_big_code ON big(code);
-- Result:
--   CREATE INDEX

EXPLAIN (COSTS OFF) SELECT * FROM big WHERE code = 'C04242';
-- Result:
--   Bitmap Heap Scan on big
--     Recheck Cond: (code = 'C04242'::text)
--     ->  Bitmap Index Scan on idx_big_code
--           Index Cond: (code = 'C04242'::text)

SELECT * FROM big WHERE code = 'C04242';
-- Result:
--      id   |  code  | amount
--   --------+--------+--------
--     94318 | C04242 |    319
--    194318 | C04242 |    319
--   (2 rows)

-- A6. Measuring with EXPLAIN ANALYZE
-- ----------------------------------
-- Run EXPLAIN ANALYZE yourself to see real timings (they vary by computer).
-- Compare 'Execution Time' before and after an index.

EXPLAIN ANALYZE SELECT * FROM big WHERE amount = 500;

-- A7. Materialized views
-- ----------------------
-- Stores the results; refresh when data changes.

DROP MATERIALIZED VIEW IF EXISTS monthly_sales;
-- Result:
--   NOTICE:  materialized view "monthly_sales" does not exist, skipping
--   DROP MATERIALIZED VIEW

CREATE MATERIALIZED VIEW monthly_sales AS SELECT DATE_TRUNC('month', order_date)::date AS month, SUM(total) AS revenue FROM orders GROUP BY 1;
-- Result:
--   SELECT 2

SELECT * FROM monthly_sales ORDER BY month;
-- Result:
--      month    | revenue 
--   ------------+----------
--    2026-05-01 |  1250.00
--    2026-06-01 | 28379.00
--   (2 rows)

UPDATE orders SET total = total + 1000 WHERE order_id = 102;
-- Result:
--   UPDATE 1

SELECT * FROM monthly_sales ORDER BY month;
-- Result:
--      month    | revenue 
--   ------------+----------
--    2026-05-01 |  1250.00
--    2026-06-01 | 28379.00
--   (2 rows)

REFRESH MATERIALIZED VIEW monthly_sales;
-- Result:
--   REFRESH MATERIALIZED VIEW

SELECT * FROM monthly_sales ORDER BY month;
-- Result:
--      month    | revenue 
--   ------------+----------
--    2026-05-01 |  1250.00
--    2026-06-01 | 29379.00
--   (2 rows)

-- A8. Listing views and indexes
-- -----------------------------
-- psql shortcuts: \dv and \di

SELECT table_name AS view_name FROM information_schema.views WHERE table_schema = 'public' ORDER BY 1;
-- Result:
--      view_name  
--   ---------------
--    order_summary
--    public_staff 
--   (2 rows)

SELECT indexname, tablename FROM pg_indexes WHERE schemaname = 'public' AND tablename IN ('big', 'orders') ORDER BY 1;
-- Result:
--     indexname   | tablename
--   --------------+-----------
--    idx_big_code | big      
--    orders_pkey  | orders   
--   (2 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Create staff_directory: employee name, city and department name (keep
-- employees without a department).
-- Solution:
CREATE OR REPLACE VIEW staff_directory AS SELECT e.name, e.city, d.name AS department FROM employees e LEFT JOIN departments d ON d.dept_id = e.dept_id;
-- Result:
--   CREATE VIEW
SELECT * FROM staff_directory ORDER BY department NULLS LAST, name;
-- Result:
--      name  |    city    | department
--   ---------+------------+------------
--    Karthik | Salem      | HR        
--    Kavin   | Salem      | HR        
--    Priya   | Chennai    | IT        
--    Ravi    | Madurai    | IT        
--    Arun    | Coimbatore | Sales     
--    Asha    | Chennai    | Sales     
--    Divya   | Chennai    | Sales     
--    Meena   | Madurai    | NULL      
--   (8 rows)

-- Exercise 2
-- Create customer_spending (name, orders, spent) and show it.
-- Solution:
CREATE OR REPLACE VIEW customer_spending AS SELECT c.name, COUNT(o.order_id) AS orders, COALESCE(SUM(o.total), 0) AS spent FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name;
-- Result:
--   CREATE VIEW
SELECT * FROM customer_spending ORDER BY spent DESC;
-- Result:
--          name       | orders |  spent  
--   ------------------+--------+----------
--    Lakshmi Textiles |      2 | 15599.00
--    Asha Traders     |      3 |  7240.00
--    Divya Mart       |      2 |  5020.00
--    Ravi Stores      |      2 |  2620.00
--    Kumar & Sons     |      1 |   150.00
--    New Age Books    |      0 |        0
--   (6 rows)

-- Exercise 3
-- Index orders(customer_id) and list the indexes on orders.
-- Solution:
CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders(customer_id);
-- Result:
--   CREATE INDEX
SELECT indexname FROM pg_indexes WHERE tablename = 'orders' ORDER BY 1;
-- Result:
--         indexname     
--   ---------------------
--    idx_orders_customer
--    orders_pkey        
--   (2 rows)

-- Exercise 4
-- Create a unique index on products(name) and show a duplicate being
-- rejected.
-- Solution:
CREATE UNIQUE INDEX idx_product_name ON products(name);
-- Result:
--   CREATE INDEX
INSERT INTO products (sku, name, price) VALUES ('PEN-02', 'Blue pen', 10);
-- Expected error:
--   ERROR:  duplicate key value violates unique constraint "idx_product_name"
--   DETAIL:  Key (name)=(Blue pen) already exists.

-- Exercise 5
-- Drop the view public_staff.
-- Solution:
DROP VIEW IF EXISTS public_staff;
-- Result:
--   DROP VIEW

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Does a view store data?
-- Answer: No — it stores the query (except materialized views in
-- PostgreSQL).
--
-- Q2. Two benefits of views?
-- Answer: Simplify complex queries; restrict which columns users can see
-- (also reuse and consistency).
--
-- Q3. What does an index avoid?
-- Answer: A full table scan.
--
-- Q4. Cost of indexes?
-- Answer: Extra storage and slower inserts/updates.
--
-- Q5. How do you see whether PostgreSQL uses an index?
-- Answer: EXPLAIN (or EXPLAIN ANALYZE) — look for Index Scan / Bitmap Index
-- Scan instead of Seq Scan.
--
-- ==========================================================================
--  SUMMARY
--   • Views are saved queries used like tables.
--   • Views simplify joins and restrict columns.
--   • Indexes speed up WHERE, JOIN and ORDER BY on large tables.
--   • Check plans with EXPLAIN; don't over-index.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
