-- ==========================================================================
--  Unit 4.8 — INSERT, UPDATE and DELETE
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Insert single and multiple rows
--   • Update rows with WHERE and calculated values
--   • Delete rows safely
--   • Use INSERT … SELECT, RETURNING and upserts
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

-- A1. INSERT one row
-- ------------------
-- List the columns, then the values in the same order.

INSERT INTO employees (name, dept_id, salary, city, hire_date) VALUES ('Zara', 2, 52000, 'Trichy', '2026-06-01');
-- Result:
--   INSERT 0 1

SELECT emp_id, name, salary, city FROM employees WHERE name = 'Zara';
-- Result:
--    emp_id | name | salary |  city 
--   --------+------+--------+--------
--         9 | Zara |  52000 | Trichy
--   (1 row)

-- A2. INSERT many rows
-- --------------------
-- One statement, several rows.

INSERT INTO products (sku, name, category, price) VALUES ('ERS-01','Eraser','Stationery',5), ('MRK-01','Marker','Stationery',30);
-- Result:
--   INSERT 0 2

SELECT sku, name, price FROM products WHERE category = 'Stationery' ORDER BY price;
-- Result:
--     sku   |   name   | price
--   --------+----------+-------
--    ERS-01 | Eraser   |  5.00
--    PEN-01 | Blue pen | 12.00
--    MRK-01 | Marker   | 30.00
--    NB-01  | Notebook | 45.00
--   (4 rows)

-- A3. RETURNING and INSERT … SELECT
-- ---------------------------------
-- Get generated values back; copy query results into another table.

INSERT INTO departments (name, building) VALUES ('Legal', 'D') RETURNING dept_id, name;
-- Result:
--    dept_id |  name
--   ---------+-------
--          5 | Legal
--   (1 row)

DROP TABLE IF EXISTS senior_staff;
-- Result:
--   NOTICE:  table "senior_staff" does not exist, skipping
--   DROP TABLE

CREATE TABLE senior_staff (emp_id INTEGER, name VARCHAR(50));
-- Result:
--   CREATE TABLE

INSERT INTO senior_staff (emp_id, name) SELECT emp_id, name FROM employees WHERE salary > 60000;
-- Result:
--   INSERT 0 3

SELECT * FROM senior_staff;
-- Result:
--    emp_id |   name 
--   --------+---------
--         1 | Asha   
--         3 | Divya  
--         8 | Karthik
--   (3 rows)

-- A4. UPDATE with WHERE
-- ---------------------
-- Check with SELECT first, then update.

SELECT name, salary FROM employees WHERE dept_id = 2;
-- Result:
--     name | salary
--   -------+--------
--    Ravi  |  48000
--    Priya |  46000
--    Zara  |  52000
--   (3 rows)

UPDATE employees SET salary = salary * 1.10 WHERE dept_id = 2;
-- Result:
--   UPDATE 3

SELECT name, salary FROM employees WHERE dept_id = 2;
-- Result:
--     name | salary
--   -------+--------
--    Ravi  |  52800
--    Priya |  50600
--    Zara  |  57200
--   (3 rows)

-- A5. DELETE with WHERE
-- ---------------------
-- Delete the items of cancelled orders, then the orders.

DELETE FROM orders WHERE status = 'cancelled' RETURNING order_id, status;
-- Result:
--    order_id |   status 
--   ----------+-----------
--         105 | cancelled
--   (1 row)

SELECT COUNT(*) AS orders_left FROM orders;
-- Result:
--    orders_left
--   -------------
--              9
--   (1 row)

-- A6. Undo a mistake with a transaction
-- -------------------------------------
-- An UPDATE without WHERE changes every row — ROLLBACK saves us.

BEGIN;
-- Result:
--   BEGIN

UPDATE employees SET salary = 1;
-- Result:
--   UPDATE 9

SELECT name, salary FROM employees ORDER BY emp_id LIMIT 3;
-- Result:
--     name | salary
--   -------+--------
--    Asha  |      1
--    Ravi  |      1
--    Divya |      1
--   (3 rows)

ROLLBACK;
-- Result:
--   ROLLBACK

SELECT name, salary FROM employees ORDER BY emp_id LIMIT 3;
-- Result:
--     name | salary
--   -------+--------
--    Asha  |  72000
--    Ravi  |  52800
--    Divya |  61000
--   (3 rows)

-- A7. Upsert with ON CONFLICT
-- ---------------------------
-- Insert, or update the existing row if the key already exists.

INSERT INTO products (sku, name, category, price) VALUES ('PEN-01', 'Blue pen', 'Stationery', 15) ON CONFLICT (sku) DO UPDATE SET price = EXCLUDED.price;
-- Result:
--   INSERT 0 1

SELECT sku, price FROM products WHERE sku = 'PEN-01';
-- Result:
--     sku   | price
--   --------+-------
--    PEN-01 | 15.00
--   (1 row)

INSERT INTO products (sku, name, price) VALUES ('PEN-01', 'Blue pen', 99) ON CONFLICT (sku) DO NOTHING;
-- Result:
--   INSERT 0 0

-- A8. TRUNCATE
-- ------------
-- Empties a whole table instantly (the table stays).

TRUNCATE TABLE senior_staff;
-- Result:
--   TRUNCATE TABLE

SELECT COUNT(*) FROM senior_staff;
-- Result:
--    count
--   -------
--        0
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Insert three new customers in one statement and return their ids.
-- Solution:
INSERT INTO customers (name, city, email) VALUES ('Sun Pharma Store','Madurai','sun@pharma.in'), ('Green Grocers','Salem','green@groc.in'), ('Tech Hub','Chennai','hello@techhub.in') RETURNING customer_id, name;
-- Result:
--    customer_id |       name      
--   -------------+------------------
--              7 | Sun Pharma Store
--              8 | Green Grocers   
--              9 | Tech Hub        
--   (3 rows)

-- Exercise 2
-- Give everyone in department 1 a 5% raise (rounded) and show the new
-- salaries.
-- Solution:
UPDATE employees SET salary = ROUND(salary * 1.05) WHERE dept_id = 1 RETURNING name, salary;
-- Result:
--     name | salary
--   -------+--------
--    Asha  |  75600
--    Divya |  64050
--    Arun  |  47250
--   (3 rows)

-- Exercise 3
-- Change the city of employee 4 to 'Erode'.
-- Solution:
UPDATE employees SET city = 'Erode' WHERE emp_id = 4 RETURNING name, city;
-- Result:
--     name |  city
--   -------+-------
--    Kavin | Erode
--   (1 row)

-- Exercise 4
-- Mark all shipped orders as delivered and show counts per status.
-- Solution:
UPDATE orders SET status = 'delivered' WHERE status = 'shipped';
-- Result:
--   UPDATE 2
SELECT status, COUNT(*) FROM orders GROUP BY status ORDER BY status;
-- Result:
--      status  | count
--   -----------+-------
--    delivered |     8
--    pending   |     1
--   (2 rows)

-- Exercise 5
-- Delete the product 'Desk lamp' (never ordered).
-- Solution:
DELETE FROM products WHERE name = 'Desk lamp' RETURNING sku;
-- Result:
--      sku  
--   ---------
--    LAMP-01
--   (1 row)

-- Exercise 6
-- Upsert: set the price of NB-01 to 50, or insert it if missing.
-- Solution:
INSERT INTO products (sku, name, category, price) VALUES ('NB-01','Notebook','Stationery',50) ON CONFLICT (sku) DO UPDATE SET price = EXCLUDED.price RETURNING sku, price;
-- Result:
--     sku  | price
--   -------+-------
--    NB-01 | 50.00
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What happens if you run UPDATE without WHERE?
-- Answer: Every row in the table is updated.
--
-- Q2. How do you insert several rows in one statement?
-- Answer: List several value groups: VALUES (...), (...), (...).
--
-- Q3. What does RETURNING do?
-- Answer: Returns values (such as generated ids) from the inserted/updated
-- rows.
--
-- Q4. What does excluded.price mean in an upsert?
-- Answer: The price from the row you tried to insert.
--
-- Q5. Safest habit before UPDATE/DELETE?
-- Answer: Run a SELECT with the same WHERE first, ideally inside a
-- transaction.
--
-- ==========================================================================
--  SUMMARY
--   • INSERT adds rows; UPDATE … SET … WHERE changes them; DELETE … WHERE removes them.
--   • Always check with SELECT first.
--   • Transactions let you roll back mistakes.
--   • ON CONFLICT performs upserts.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
