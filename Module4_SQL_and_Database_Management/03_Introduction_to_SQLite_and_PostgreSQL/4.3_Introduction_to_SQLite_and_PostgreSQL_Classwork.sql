-- ==========================================================================
--  Unit 4.3 — Introduction to SQLite and PostgreSQL
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Use SQLite from Python
--   • Compare SQLite and PostgreSQL
--   • Inspect a SQLite database
--   • Recognise small SQL differences between the two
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

-- A1. Which server am I connected to?
-- -----------------------------------
-- Useful first checks in any PostgreSQL session.

SELECT version();
-- Result:
--                                                                    version                                                                 
--   ------------------------------------------------------------------------------------------------------------------------------------------
--    PostgreSQL 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1) on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, 64-bit
--   (1 row)

SELECT current_database() AS database, current_user AS user_name;
-- Result:
--     database  | user_name
--   ------------+-----------
--    upsynz_sql | postgres 
--   (1 row)

-- A2. Auto-numbered ids
-- ---------------------
-- PostgreSQL uses GENERATED … AS IDENTITY (or SERIAL). SQLite uses INTEGER
-- PRIMARY KEY.

INSERT INTO departments (name, building) VALUES ('Finance', 'D') RETURNING dept_id, name;
-- Result:
--    dept_id |   name 
--   ---------+---------
--          5 | Finance
--   (1 row)

-- A3. PostgreSQL is strict about types
-- ------------------------------------
-- SQLite would store 'hello' in an INTEGER column; PostgreSQL refuses it.

DROP TABLE IF EXISTS strict_demo;
-- Result:
--   NOTICE:  table "strict_demo" does not exist, skipping
--   DROP TABLE

CREATE TABLE strict_demo (n INTEGER);
-- Result:
--   CREATE TABLE

INSERT INTO strict_demo VALUES ('hello');
-- Expected error:
--   ERROR:  invalid input syntax for type integer: "hello"

INSERT INTO strict_demo VALUES ('42');
-- Result:
--   INSERT 0 1

SELECT n, pg_typeof(n) FROM strict_demo;
-- Result:
--    n  | pg_typeof
--   ----+-----------
--    42 | integer  
--   (1 row)

-- A4. Rich data types
-- -------------------
-- BOOLEAN, DATE arithmetic, arrays and JSON are built in.

SELECT true AS is_active, DATE '2026-06-15' + 30 AS due_date, ARRAY['python', 'sql'] AS skills, '{"a": 1}'::jsonb AS settings;
-- Result:
--    is_active |  due_date  |       skills      | settings
--   -----------+------------+-------------------+----------
--    true      | 2026-07-15 | ['python', 'sql'] | {'a': 1}
--   (1 row)

-- A5. SQLite vs PostgreSQL equivalents
-- ------------------------------------
-- Task              SQLite                     PostgreSQL
-- Today             date('now')                CURRENT_DATE
-- Year of a date    strftime('%Y', d)          EXTRACT(YEAR FROM d)
-- List tables       .tables                    \dt
-- Describe table    PRAGMA table_info(t)       \d t
-- Ignore case       LIKE (ASCII only)          ILIKE

SELECT CURRENT_DATE AS today, EXTRACT(YEAR FROM DATE '2026-06-15') AS year, 'ASHA' ILIKE 'asha' AS same_ignoring_case;
-- Result:
--      today    | year | same_ignoring_case
--   ------------+------+--------------------
--    2026-11-10 | 2026 | true              
--   (1 row)

-- A6. The same core SQL works in both
-- -----------------------------------
-- This query runs unchanged in SQLite and PostgreSQL.

SELECT city, COUNT(*) AS staff FROM employees GROUP BY city ORDER BY staff DESC, city;
-- Result:
--       city    | staff
--   ------------+-------
--    Chennai    |     3
--    Madurai    |     2
--    Salem      |     2
--    Coimbatore |     1
--   (4 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Create a notes table with an identity id and a NOT NULL body; insert two
-- notes and show them.
-- Solution:
DROP TABLE IF EXISTS notes;
-- Result:
--   NOTICE:  table "notes" does not exist, skipping
--   DROP TABLE
CREATE TABLE notes (id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, body TEXT NOT NULL);
-- Result:
--   CREATE TABLE
INSERT INTO notes (body) VALUES ('Learn SQL'), ('Install pgAdmin');
-- Result:
--   INSERT 0 2
SELECT * FROM notes;
-- Result:
--    id |       body     
--   ----+-----------------
--     1 | Learn SQL      
--     2 | Install pgAdmin
--   (2 rows)

-- Exercise 2
-- Show the data type PostgreSQL uses for price, hire_date and name
-- (pg_typeof).
-- Solution:
SELECT pg_typeof(p.price) AS price_type, pg_typeof(e.hire_date) AS date_type, pg_typeof(e.name) AS name_type FROM products p, employees e LIMIT 1;
-- Result:
--    price_type | date_type |     name_type    
--   ------------+-----------+-------------------
--    numeric    | date      | character varying
--   (1 row)

-- Exercise 3
-- Show what happens when you insert a value that does not fit VARCHAR(5)
-- into departments.building.
-- Solution:
INSERT INTO departments (name, building) VALUES ('Admin', 'Block-A2');
-- Expected error:
--   ERROR:  value too long for type character varying(5)

-- Exercise 4
-- Show today's date, the year 30 days from now, and whether 'Chennai' ILIKE
-- 'chen%'.
-- Solution:
SELECT CURRENT_DATE IS NOT NULL AS has_today, 'Chennai' ILIKE 'chen%' AS matches;
-- Result:
--    has_today | matches
--   -----------+---------
--    true      | true   
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Does SQLite need a server?
-- Answer: No — it is a library that reads and writes a single file.
--
-- Q2. Which is better for many users writing at once?
-- Answer: PostgreSQL.
--
-- Q3. psql command to list tables?
-- Answer: \dt
--
-- Q4. How does SQLite auto-number ids?
-- Answer: INTEGER PRIMARY KEY.
--
-- Q5. What is SQLite type affinity?
-- Answer: Declared types are preferences; SQLite may store other types
-- unless the table is STRICT.
--
-- ==========================================================================
--  SUMMARY
--   • SQLite: embedded, one file, built into Python.
--   • PostgreSQL: client–server, multi-user, strict types.
--   • Core SQL is shared; some functions and commands differ.
--   • Practise in SQLite, deploy on PostgreSQL.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
