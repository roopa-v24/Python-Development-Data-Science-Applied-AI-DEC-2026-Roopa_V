-- ==========================================================================
--  Unit 4.5 — Database Creation and Management
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Create, inspect and remove databases
--   • Organise tables with schemas
--   • Manage users and privileges
--   • Back up and restore databases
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

-- A1. Create, rename and drop a database
-- --------------------------------------
-- Run these one at a time. CREATE/DROP DATABASE cannot run inside a
-- transaction, and you cannot drop the database you are connected to.

DROP DATABASE IF EXISTS college_demo;
-- Result:
--   NOTICE:  database "college_demo" does not exist, skipping
--   DROP DATABASE

CREATE DATABASE college_demo;
-- Result:
--   CREATE DATABASE

ALTER DATABASE college_demo RENAME TO campus_demo;
-- Result:
--   ALTER DATABASE

SELECT datname FROM pg_database WHERE datname LIKE '%_demo';
-- Result:
--      datname  
--   -------------
--    campus_demo
--   (1 row)

DROP DATABASE campus_demo;
-- Result:
--   DROP DATABASE

-- A2. Schemas organise tables
-- ---------------------------
-- A schema is like a folder inside a database. The default is public.

DROP SCHEMA IF EXISTS exams CASCADE;
-- Result:
--   NOTICE:  drop cascades to table exams.results
--   DROP SCHEMA

CREATE SCHEMA exams;
-- Result:
--   CREATE SCHEMA

CREATE TABLE exams.results (student_id INTEGER, subject VARCHAR(30), marks INTEGER);
-- Result:
--   CREATE TABLE

INSERT INTO exams.results VALUES (1, 'Maths', 88), (2, 'Maths', 74);
-- Result:
--   INSERT 0 2

SELECT * FROM exams.results;
-- Result:
--    student_id | subject | marks
--   ------------+---------+-------
--             1 | Maths   |    88
--             2 | Maths   |    74
--   (2 rows)

SELECT table_schema, table_name FROM information_schema.tables WHERE table_schema IN ('public', 'exams') ORDER BY 1, 2;
-- Result:
--    table_schema |  table_name
--   --------------+-------------
--    exams        | results    
--    public       | accounts   
--    public       | customers  
--    public       | departments
--    public       | employees  
--    public       | order_items
--    public       | orders     
--    public       | products   
--   (8 rows)

-- A3. search_path
-- ---------------
-- search_path decides which schemas are searched when you write a table
-- name without a schema.

SHOW search_path;
-- Result:
--      search_path  
--   -----------------
--    "$user", public
--   (1 row)

-- A4. Roles and privileges
-- ------------------------
-- Give each application its own login with only the rights it needs. (The
-- first statement cleans up if you ran this before.)

DO $$ BEGIN IF EXISTS (SELECT FROM pg_roles WHERE rolname = 'college_app') THEN EXECUTE 'DROP OWNED BY college_app'; EXECUTE 'DROP ROLE college_app'; END IF; END $$;
-- Result:
--   DO

CREATE ROLE college_app LOGIN PASSWORD 'change-me';
-- Result:
--   CREATE ROLE

GRANT USAGE ON SCHEMA public TO college_app;
-- Result:
--   GRANT

GRANT SELECT, INSERT ON ALL TABLES IN SCHEMA public TO college_app;
-- Result:
--   GRANT

SELECT has_table_privilege('college_app', 'employees', 'SELECT') AS can_select, has_table_privilege('college_app', 'employees', 'DELETE') AS can_delete;
-- Result:
--    can_select | can_delete
--   ------------+------------
--    true       | false     
--   (1 row)

REVOKE INSERT ON ALL TABLES IN SCHEMA public FROM college_app;
-- Result:
--   REVOKE

SELECT has_table_privilege('college_app', 'employees', 'INSERT') AS can_insert_now;
-- Result:
--    can_insert_now
--   ----------------
--    false         
--   (1 row)

-- A5. Database size and table sizes
-- ---------------------------------
-- Monitor growth with the size functions.

SELECT relname AS table_name, n_live_tup AS approx_rows FROM pg_stat_user_tables WHERE schemaname = 'public' AND relname IN ('employees','orders','order_items') ORDER BY relname;
-- Result:
--     table_name | approx_rows
--   -------------+-------------
--    employees   |           8
--    order_items |          15
--    orders      |          10
--   (3 rows)

SELECT pg_size_pretty(pg_total_relation_size('orders')) IS NOT NULL AS size_known;
-- Result:
--    size_known
--   ------------
--    true      
--   (1 row)

-- A6. Backup and restore (run in a terminal, not in SQL)
-- ------------------------------------------------------
-- pg_dump -U postgres -d upsynz_sql -f upsynz_backup.sql
-- createdb -U postgres upsynz_copy
-- psql -U postgres -d upsynz_copy -f upsynz_backup.sql
-- pgAdmin: right-click a database → Backup… / Restore…

SELECT 'Back up before every big change!' AS reminder;
-- Result:
--                reminder            
--   ----------------------------------
--    Back up before every big change!
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Create a database library_demo, list it, then drop it.
-- Solution:
DROP DATABASE IF EXISTS library_demo;
-- Result:
--   NOTICE:  database "library_demo" does not exist, skipping
--   DROP DATABASE
CREATE DATABASE library_demo;
-- Result:
--   CREATE DATABASE
SELECT datname FROM pg_database WHERE datname = 'library_demo';
-- Result:
--      datname   
--   --------------
--    library_demo
--   (1 row)
DROP DATABASE library_demo;
-- Result:
--   DROP DATABASE

-- Exercise 2
-- Create a schema archive with a table old_orders that copies all cancelled
-- orders.
-- Solution:
DROP SCHEMA IF EXISTS archive CASCADE;
-- Result:
--   NOTICE:  drop cascades to table archive.old_orders
--   DROP SCHEMA
CREATE SCHEMA archive;
-- Result:
--   CREATE SCHEMA
CREATE TABLE archive.old_orders AS SELECT * FROM orders WHERE status = 'cancelled';
-- Result:
--   SELECT 1
SELECT order_id, status FROM archive.old_orders;
-- Result:
--    order_id |   status 
--   ----------+-----------
--         105 | cancelled
--   (1 row)

-- Exercise 3
-- Create a read-only role reader that can SELECT from all tables in public,
-- and check it cannot UPDATE.
-- Solution:
DO $$ BEGIN IF EXISTS (SELECT FROM pg_roles WHERE rolname = 'reader') THEN EXECUTE 'DROP OWNED BY reader'; EXECUTE 'DROP ROLE reader'; END IF; END $$;
-- Result:
--   DO
CREATE ROLE reader LOGIN PASSWORD 'change-me';
-- Result:
--   CREATE ROLE
GRANT USAGE ON SCHEMA public TO reader;
-- Result:
--   GRANT
GRANT SELECT ON ALL TABLES IN SCHEMA public TO reader;
-- Result:
--   GRANT
SELECT has_table_privilege('reader', 'orders', 'SELECT') AS can_read, has_table_privilege('reader', 'orders', 'UPDATE') AS can_update;
-- Result:
--    can_read | can_update
--   ----------+------------
--    true     | false     
--   (1 row)

-- Exercise 4
-- List all roles that can log in (excluding system roles starting with
-- pg_).
-- Solution:
SELECT rolname FROM pg_roles WHERE rolcanlogin AND rolname NOT LIKE 'pg\_%' ORDER BY rolname;
-- Result:
--      rolname  
--   -------------
--    college_app
--    postgres   
--    reader     
--   (3 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Command to create a PostgreSQL database?
-- Answer: CREATE DATABASE name;
--
-- Q2. What is a schema?
-- Answer: A named group of tables inside a database; the default is
-- public.
--
-- Q3. Tool to back up a PostgreSQL database?
-- Answer: pg_dump.
--
-- Q4. How is a SQLite database created?
-- Answer: By connecting to a file name that doesn't exist yet.
--
-- Q5. Why create separate roles for apps?
-- Answer: Least privilege — the app can do only what it needs; never use
-- the superuser.
--
-- ==========================================================================
--  SUMMARY
--   • Server → database → schema → table.
--   • CREATE / ALTER / DROP DATABASE manage databases.
--   • Roles with GRANT/REVOKE control access.
--   • pg_dump (PostgreSQL) and backup()/iterdump (SQLite) protect data.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
