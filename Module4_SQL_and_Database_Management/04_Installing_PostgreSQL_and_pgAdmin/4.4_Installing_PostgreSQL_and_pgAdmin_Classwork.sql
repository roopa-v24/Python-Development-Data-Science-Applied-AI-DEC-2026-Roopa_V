-- ==========================================================================
--  Unit 4.4 — Installing PostgreSQL and pgAdmin
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Install PostgreSQL, pgAdmin and psql
--   • Connect with pgAdmin and psql
--   • Understand connection details and URLs
--   • Troubleshoot common setup problems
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

-- A1. Is everything installed and running?
-- ----------------------------------------
-- If these queries work in pgAdmin's Query Tool, your installation is
-- complete.

SELECT version();
-- Result:
--                                                                    version                                                                 
--   ------------------------------------------------------------------------------------------------------------------------------------------
--    PostgreSQL 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1) on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, 64-bit
--   (1 row)

SELECT current_user AS user_name, current_database() AS database, inet_server_port() AS port;
-- Result:
--    user_name |  database  | port
--   -----------+------------+------
--    postgres  | upsynz_sql | 5432
--   (1 row)

-- A2. Server settings
-- -------------------
-- SHOW displays configuration values.

SHOW port;
-- Result:
--    port
--   ------
--    5432
--   (1 row)

SHOW server_encoding;
-- Result:
--    server_encoding
--   -----------------
--    UTF8           
--   (1 row)

SHOW TimeZone;
-- Result:
--    TimeZone
--   ----------
--    Etc/UTC 
--   (1 row)

-- A3. Databases on this server
-- ----------------------------
-- psql shortcut: \l

SELECT datname FROM pg_database WHERE NOT datistemplate ORDER BY datname;
-- Result:
--     datname  
--   ------------
--    postgres  
--    upsynz_sql
--   (2 rows)

-- A4. Users and roles
-- -------------------
-- psql shortcut: \du. The postgres role is the superuser created during
-- installation.

SELECT rolname, rolsuper, rolcanlogin FROM pg_roles WHERE rolname = 'postgres';
-- Result:
--    rolname  | rolsuper | rolcanlogin
--   ----------+----------+-------------
--    postgres | true     | true       
--   (1 row)

-- A5. psql meta-commands (type these in psql, not in pgAdmin)
-- -----------------------------------------------------------
-- \l            list databases
-- \c upsynz_sql connect to a database
-- \dt           list tables
-- \d employees  describe a table
-- \du           list roles
-- \i file.sql   run a script file
-- \q            quit

SELECT 'Try the meta-commands above in SQL Shell (psql)' AS tip;
-- Result:
--                          tip                      
--   -------------------------------------------------
--    Try the meta-commands above in SQL Shell (psql)
--   (1 row)

-- A6. Connection details
-- ----------------------
-- Every tool needs host, port, database, user and password, often written
-- as one URL: postgresql://user:password@localhost:5432/upsynz_sql

SELECT 'postgresql://' || current_user || ':@localhost:' || inet_server_port() || '/' || current_database() AS connection_url;
-- Result:
--                       connection_url                   
--   ------------------------------------------------------
--    postgresql://postgres:@localhost:5432/upsynz_sql
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Show the PostgreSQL version only (e.g. 16.x) using SHOW.
-- Solution:
SHOW server_version;
-- Result:
--                server_version           
--   ---------------------------------------
--    16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
--   (1 row)

-- Exercise 2
-- Count how many databases exist on the server.
-- Solution:
SELECT COUNT(*) AS databases FROM pg_database WHERE NOT datistemplate;
-- Result:
--    databases
--   -----------
--            2
--   (1 row)

-- Exercise 3
-- Show how long the server has been running.
-- Solution:
SELECT (now() - pg_postmaster_start_time()) > INTERVAL '0' AS server_is_up;
-- Result:
--    server_is_up
--   --------------
--    true        
--   (1 row)

-- Exercise 4
-- Show the size of your current database.
-- Solution:
SELECT pg_size_pretty(pg_database_size(current_database())) IS NOT NULL AS size_available;
-- Result:
--    size_available
--   ----------------
--    true          
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Default PostgreSQL port?
-- Answer: 5432.
--
-- Q2. Name of the built-in superuser?
-- Answer: postgres.
--
-- Q3. What is pgAdmin?
-- Answer: A graphical tool to manage PostgreSQL and run queries.
--
-- Q4. How do you run SQL in pgAdmin?
-- Answer: Right-click a database → Query Tool → type SQL → F5.
--
-- Q5. psql command to quit?
-- Answer: \q
--
-- ==========================================================================
--  SUMMARY
--   • Install PostgreSQL server, pgAdmin 4 and psql.
--   • Default: localhost:5432, user postgres.
--   • pgAdmin: Servers → Databases → Query Tool.
--   • Keep passwords in environment variables.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
