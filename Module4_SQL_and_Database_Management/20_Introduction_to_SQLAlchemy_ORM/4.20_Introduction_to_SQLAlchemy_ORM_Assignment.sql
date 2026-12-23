-- ==========================================================================
--  Unit 4.20 — Introduction to SQLAlchemy ORM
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

-- A1. What is an ORM? List three advantages and two disadvantages.
-- Your answer:
--
--

-- A2. Explain engine, model, session and query in SQLAlchemy.
-- Your answer:
--
--

-- A3. How is a table defined as a model in SQLAlchemy 2.x?
-- Your answer:
--
--

-- A4. Explain how relationships are defined and used.
-- Your answer:
--
--

-- A5. Compare equivalent SQL and ORM code for SELECT, INSERT, UPDATE and
-- DELETE.
-- Your answer:
--
--

-- A6. How would you switch an ORM application from SQLite to PostgreSQL?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Write the CREATE TABLE statement that a Student model (id, name,
-- city, marks) would generate.
-- Your SQL:



-- B2. Write the INSERT statements a session.add_all() of five students
-- would send, inside BEGIN … COMMIT.
-- Your SQL:



-- B3. Write the SQL for select(Student).where(Student.marks >
-- 75).order_by(Student.marks.desc()).
-- Your SQL:



-- B4. Write the SQL for updating one student's city and deleting another
-- (as SQLAlchemy would).
-- Your SQL:



-- B5. Create a teachers table and add teacher_id to students as a foreign
-- key (what relationship() needs).
-- Your SQL:



-- B6. Write the JOIN query that loads each teacher with their students.
-- Your SQL:



-- B7. Write the engine URL for a PostgreSQL database named school (as a
-- comment).
-- Your SQL:



-- B8. Write (as comments) the SQLAlchemy model classes for Student and
-- Teacher that match your tables.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Design the SQL schema for a small ORM-based app (authors, books with
-- a foreign key to authors). Write the CREATE TABLE statements, the SQL an
-- ORM would send to add one author with two books in one transaction, and
-- the SQL for 'all books by an author ordered by title'. Add the matching
-- SQLAlchemy model classes as comments.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
