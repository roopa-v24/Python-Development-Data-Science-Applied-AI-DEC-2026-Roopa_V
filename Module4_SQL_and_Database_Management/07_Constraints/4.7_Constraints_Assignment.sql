-- ==========================================================================
--  Unit 4.7 — Constraints – PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL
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

-- A1. What are constraints and why are they important?
-- Your answer:
--
--

-- A2. Explain PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK and DEFAULT
-- with examples.
-- Your answer:
--
--

-- A3. Differentiate PRIMARY KEY and UNIQUE.
-- Your answer:
--
--

-- A4. Explain ON DELETE CASCADE, SET NULL and RESTRICT with examples.
-- Your answer:
--
--

-- A5. What is a composite primary key? Give an example.
-- Your answer:
--
--

-- A6. How do you add a constraint to an existing table in PostgreSQL?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Create members with id PK, email UNIQUE NOT NULL, name NOT NULL, age
-- CHECK (age >= 10), status DEFAULT 'active'.
-- Your SQL:



-- B2. Insert two valid members and show the default status.
-- Your SQL:



-- B3. Demonstrate a UNIQUE violation and paste the error.
-- Your SQL:



-- B4. Create loans with a foreign key to members using ON DELETE CASCADE,
-- and insert two loans.
-- Your SQL:



-- B5. Delete a member and show that their loans were deleted.
-- Your SQL:



-- B6. Show that inserting a loan for a non-existent member fails.
-- Your SQL:



-- B7. Create a table with a composite primary key and demonstrate a
-- duplicate-key error.
-- Your SQL:



-- B8. Add a named CHECK constraint to an existing table with ALTER TABLE …
-- ADD CONSTRAINT, then list the table's constraints.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Design a hotel booking schema (rooms, guests, bookings) with
-- constraints guaranteeing: unique room numbers, every booking refers to a
-- real guest and room, check_out > check_in, and deleting a guest deletes
-- their bookings. Create it and prove each rule with one rejected insert or
-- delete.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
