-- ==========================================================================
--  Unit 4.3 — Introduction to SQLite and PostgreSQL
--  ASSIGNMENT
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Name: ______________________   Roll No.: __________   Date: __________
--
--  Instructions
--   • Run 00_company_database_postgresql.sql first to get fresh sample data.
--   • Answer Section A in comments (lines starting with --).
--   • Write your SQL for Sections B and C below each question.
--   • Run every query and make sure it works before submitting.
--   • Submit this .sql file with all your answers.
-- ==========================================================================

-- ==========================================================================
--  SECTION A — CONCEPT QUESTIONS (answer in comments)
-- ==========================================================================

-- A1. Explain embedded vs client–server databases.
-- Your answer:
--
--

-- A2. Compare SQLite and PostgreSQL under six headings.
-- Your answer:
--
--

-- A3. List three real uses of SQLite and three of PostgreSQL.
-- Your answer:
--
--

-- A4. What is type affinity in SQLite?
-- Your answer:
--
--

-- A5. List four SQL differences between SQLite and PostgreSQL.
-- Your answer:
--
--

-- A6. Why is PostgreSQL preferred for a multi-user web application?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Show the PostgreSQL version and the current database name.
-- Your SQL:



-- B2. Create a table school_students with an identity id, name, city and an
-- active BOOLEAN with default true.
-- Your SQL:



-- B3. Insert three students without giving ids and show the generated ids
-- with RETURNING.
-- Your SQL:



-- B4. Show that PostgreSQL rejects text in an INTEGER column (paste the
-- error).
-- Your SQL:



-- B5. Use pg_typeof to show the type of 3, 3.5, 'abc', true and
-- CURRENT_DATE.
-- Your SQL:



-- B6. Write a query that returns today's date and the date 45 days from
-- today.
-- Your SQL:



-- B7. Write (as comments) the SQLite equivalents of three PostgreSQL
-- commands you used.
-- Your SQL:



-- B8. Write a query using ILIKE to find employees whose city starts with
-- 'ch' in any case.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write a comparison script: create the same small table (id, name,
-- joined DATE, active BOOLEAN) once in PostgreSQL and once in SQLite (the
-- SQLite version as comments or a separate file run in DB Browser /
-- sqlite3). List at least five differences you noticed as comments.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
