-- ==========================================================================
--  Unit 4.4 — Installing PostgreSQL and pgAdmin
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

-- A1. List the steps to install PostgreSQL and pgAdmin on Windows.
-- Your answer:
--
--

-- A2. What are pgAdmin, psql and the PostgreSQL server? How do they relate?
-- Your answer:
--
--

-- A3. Explain each part of postgresql://user:pass@localhost:5432/college.
-- Your answer:
--
--

-- A4. List six psql meta-commands with their purpose.
-- Your answer:
--
--

-- A5. Explain how to connect to a server in pgAdmin step by step.
-- Your answer:
--
--

-- A6. Describe three common installation problems and their fixes.
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Run SELECT version(); in pgAdmin's Query Tool and paste the result as
-- a comment.
-- Your SQL:



-- B2. Show the current user, current database and port in one query.
-- Your SQL:



-- B3. List all non-template databases on your server.
-- Your SQL:



-- B4. Show the server encoding and time zone.
-- Your SQL:



-- B5. In psql, run \l and \du and paste the output as comments.
-- Your SQL:



-- B6. Write the connection URL for user admin, password pass123, database
-- shop on the default host and port (as a comment).
-- Your SQL:



-- B7. Show the size of your database in a human-readable form with
-- pg_size_pretty.
-- Your SQL:



-- B8. Write, as comments, how you would fix: (a) psql is not recognized,
-- (b) password authentication failed, (c) connection refused.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Write a short setup checklist (as comments, 8–10 steps) for a
-- classmate on your operating system, then write five SQL queries they
-- should run to confirm the installation works, with the output you got.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
