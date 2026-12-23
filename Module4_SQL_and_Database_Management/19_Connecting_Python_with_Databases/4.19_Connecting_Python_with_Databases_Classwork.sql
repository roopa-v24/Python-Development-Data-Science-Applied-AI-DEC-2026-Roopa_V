-- ==========================================================================
--  Unit 4.19 — Connecting Python with Databases
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Understand how Python drivers send SQL to PostgreSQL
--   • Create a limited login role for an application
--   • Use parameters with PREPARE / EXECUTE and see why they prevent SQL injection
--   • Write the bulk-insert and report queries that Python scripts run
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

-- A1. How Python sends queries
-- ----------------------------
-- A Python driver (sqlite3, psycopg) connects, sends SQL with parameters,
-- fetches rows and commits.
-- In psycopg the Python looks like this:
--
--   import psycopg
--   with psycopg.connect("dbname=upsynz_sql user=college_app
--   password=change-me") as conn:
--       rows = conn.execute("SELECT name FROM employees WHERE city = %s",
--       ("Chennai",)).fetchall()
--
-- The %s placeholders become $1, $2 … on the server — exactly what PREPARE
-- shows below.

SELECT current_user AS connected_as, current_database() AS database;
-- Result:
--    connected_as |  database 
--   --------------+------------
--    postgres     | upsynz_sql
--   (1 row)

-- A2. A dedicated login for the application
-- -----------------------------------------
-- Apps should connect with their own limited role, never as postgres.

DO $$ BEGIN IF EXISTS (SELECT FROM pg_roles WHERE rolname = 'college_app') THEN EXECUTE 'DROP OWNED BY college_app'; EXECUTE 'DROP ROLE college_app'; END IF; END $$;
-- Result:
--   DO

CREATE ROLE college_app LOGIN PASSWORD 'change-me';
-- Result:
--   CREATE ROLE

GRANT USAGE ON SCHEMA public TO college_app;
-- Result:
--   GRANT

GRANT SELECT, INSERT, UPDATE ON employees, customers, orders TO college_app;
-- Result:
--   GRANT

SELECT table_name, STRING_AGG(privilege_type, ', ' ORDER BY privilege_type) AS privileges FROM information_schema.role_table_grants WHERE grantee = 'college_app' GROUP BY table_name ORDER BY table_name;
-- Result:
--    table_name |       privileges      
--   ------------+------------------------
--    customers  | INSERT, SELECT, UPDATE
--    employees  | INSERT, SELECT, UPDATE
--    orders     | INSERT, SELECT, UPDATE
--   (3 rows)

-- A3. Parameters with PREPARE / EXECUTE
-- -------------------------------------
-- A prepared statement has placeholders ($1, $2) that are filled with
-- values later — the safe way to pass user input.

PREPARE find_staff(TEXT, INTEGER) AS SELECT name, city, salary FROM employees WHERE city = $1 AND salary >= $2 ORDER BY salary DESC;
-- Result:
--   PREPARE

EXECUTE find_staff('Chennai', 45000);
-- Result:
--     name |   city  | salary
--   -------+---------+--------
--    Asha  | Chennai |  72000
--    Divya | Chennai |  61000
--    Priya | Chennai |  46000
--   (3 rows)

EXECUTE find_staff('Salem', 0);
-- Result:
--      name  |  city | salary
--   ---------+-------+--------
--    Karthik | Salem |  70000
--    Kavin   | Salem |  36000
--   (2 rows)

DEALLOCATE find_staff;
-- Result:
--   DEALLOCATE

-- A4. SQL injection: why parameters matter
-- ----------------------------------------
-- If code glues user input into SQL text, a value like  x' OR '1'='1
-- changes the meaning of the query. Below, the first query is what an
-- f-string would build; the second passes the same input as a parameter.

SELECT name FROM customers WHERE name = 'x' OR '1'='1';
-- Result:
--          name      
--   ------------------
--    Asha Traders    
--    Ravi Stores     
--    Divya Mart      
--    Kumar & Sons    
--    Lakshmi Textiles
--    New Age Books   
--   (6 rows)

PREPARE find_customer(TEXT) AS SELECT name FROM customers WHERE name = $1;
-- Result:
--   PREPARE

EXECUTE find_customer('x'' OR ''1''=''1');
-- Result:
--    name
--   ------
--   (0 rows)

DEALLOCATE find_customer;
-- Result:
--   DEALLOCATE

-- A5. Bulk inserts
-- ----------------
-- Drivers send many rows at once (executemany / COPY). In SQL, a multi-row
-- INSERT does the same. psql's \copy loads a CSV file from your computer:
-- \copy employees(name, dept_id, salary, city) FROM 'new_staff.csv' CSV
-- HEADER

INSERT INTO employees (name, dept_id, salary, city) VALUES ('Nila', 2, 51000, 'Trichy'), ('Vikram', 1, 58000, 'Chennai'), ('Sara', 4, 62000, 'Madurai') RETURNING emp_id, name;
-- Result:
--    emp_id |  name 
--   --------+--------
--         9 | Nila  
--        10 | Vikram
--        11 | Sara  
--   (3 rows)

-- A6. Queries a reporting script would run
-- ----------------------------------------
-- pandas.read_sql_query(sql, conn) turns results like these into a
-- DataFrame for Excel reports.

SELECT dept_id, COUNT(*) AS staff, ROUND(AVG(salary)) AS avg_salary FROM employees GROUP BY dept_id ORDER BY dept_id NULLS LAST;
-- Result:
--    dept_id | staff | avg_salary
--   ---------+-------+------------
--          1 |     4 |      59000
--          2 |     3 |      48333
--          3 |     2 |      53000
--          4 |     1 |      62000
--       NULL |     1 |      40000
--   (5 rows)

-- A7. Who is connected?
-- ---------------------
-- Each Python program, pgAdmin tab and psql window is a separate
-- connection.

SELECT COUNT(*) > 0 AS has_connections FROM pg_stat_activity WHERE datname = current_database();
-- Result:
--    has_connections
--   -----------------
--    true           
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Prepare a statement that returns orders for a given status and minimum
-- total, then run it twice.
-- Solution:
PREPARE orders_by(TEXT, NUMERIC) AS SELECT order_id, total FROM orders WHERE status = $1 AND total >= $2 ORDER BY total DESC;
-- Result:
--   PREPARE
EXECUTE orders_by('delivered', 2000);
-- Result:
--    order_id |  total 
--   ----------+---------
--         107 | 5600.00
--         109 | 4300.00
--         103 | 3890.00
--         106 | 2100.00
--   (4 rows)
EXECUTE orders_by('shipped', 0);
-- Result:
--    order_id | total 
--   ----------+--------
--         104 | 720.00
--         110 | 275.00
--   (2 rows)
DEALLOCATE orders_by;
-- Result:
--   DEALLOCATE

-- Exercise 2
-- Show that college_app cannot DELETE from employees.
-- Solution:
SELECT has_table_privilege('college_app', 'employees', 'DELETE') AS can_delete;
-- Result:
--    can_delete
--   ------------
--    false     
--   (1 row)

-- Exercise 3
-- Prepare an INSERT for customers with three parameters and execute it.
-- Solution:
PREPARE add_customer(TEXT, TEXT, TEXT) AS INSERT INTO customers (name, city, email) VALUES ($1, $2, $3) RETURNING customer_id;
-- Result:
--   PREPARE
EXECUTE add_customer('Metro Books', 'Madurai', 'metro@books.in');
-- Result:
--    customer_id
--   -------------
--              7
--   (1 row)
DEALLOCATE add_customer;
-- Result:
--   DEALLOCATE

-- Exercise 4
-- Write the report query a Python script would export: orders with customer
-- names in June 2026.
-- Solution:
SELECT o.order_id, c.name, o.order_date, o.total FROM orders o JOIN customers c USING (customer_id) WHERE o.order_date >= '2026-06-01' AND o.order_date < '2026-07-01' ORDER BY o.order_date;
-- Result:
--    order_id |       name       | order_date |  total 
--   ----------+------------------+------------+---------
--         102 | Ravi Stores      | 2026-06-01 |  640.00
--         103 | Asha Traders     | 2026-06-03 | 3890.00
--         104 | Divya Mart       | 2026-06-05 |  720.00
--         105 | Kumar & Sons     | 2026-06-07 |  150.00
--         106 | Asha Traders     | 2026-06-10 | 2100.00
--         107 | Lakshmi Textiles | 2026-06-12 | 5600.00
--         108 | Ravi Stores      | 2026-06-14 |  980.00
--         109 | Divya Mart       | 2026-06-18 | 4300.00
--         110 | Lakshmi Textiles | 2026-06-20 |  275.00
--   (9 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Steps of the DB-API workflow?
-- Answer: connect → (cursor) → execute → fetch → commit → close.
--
-- Q2. Placeholder style in sqlite3 and psycopg?
-- Answer: ? (or :name) in sqlite3; %s in psycopg.
--
-- Q3. Why never use f-strings to insert values into SQL?
-- Answer: It allows SQL injection; parameters keep values separate from the
-- SQL.
--
-- Q4. What does executemany do?
-- Answer: Runs one statement for many parameter sets — ideal for bulk
-- inserts.
--
-- Q5. pandas function to load a query?
-- Answer: pd.read_sql_query(sql, connection).
--
-- ==========================================================================
--  SUMMARY
--   • DB-API: connect, execute, fetch, commit, close.
--   • Always pass values as parameters.
--   • sqlite3.Row gives access by column name; executemany bulk-inserts.
--   • pandas reads and writes SQL; psycopg connects to PostgreSQL.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
