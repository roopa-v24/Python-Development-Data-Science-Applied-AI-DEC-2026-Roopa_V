-- ==========================================================================
--  Unit 4.20 — Introduction to SQLAlchemy ORM
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Understand how an ORM maps classes to tables and objects to rows
--   • Read the SQL that SQLAlchemy generates for add, select, update and delete
--   • Create tables that match ORM models, including relationships
--   • Write engine URLs for SQLite and PostgreSQL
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

-- A1. What an ORM does
-- --------------------
-- SQLAlchemy maps Python classes to tables and objects to rows, and writes
-- the SQL for you. For example:
--
--   class Employee(Base):
--       __tablename__ = "orm_employees"
--       emp_id: Mapped[int] = mapped_column(primary_key=True)
--       name:   Mapped[str] = mapped_column(String(80))
--       salary: Mapped[int]
--       dept_id: Mapped[int | None] =
--       mapped_column(ForeignKey("orm_departments.dept_id"))
--
-- Base.metadata.create_all(engine) creates tables like the ones below.

DROP TABLE IF EXISTS orm_employees, orm_departments;
-- Result:
--   NOTICE:  table "orm_departments" does not exist, skipping
--   NOTICE:  table "orm_employees" does not exist, skipping
--   DROP TABLE

CREATE TABLE orm_departments (dept_id SERIAL PRIMARY KEY, name VARCHAR(50) NOT NULL UNIQUE);
-- Result:
--   CREATE TABLE

CREATE TABLE orm_employees (emp_id SERIAL PRIMARY KEY, name VARCHAR(80) NOT NULL, salary INTEGER NOT NULL, dept_id INTEGER REFERENCES orm_departments(dept_id));
-- Result:
--   CREATE TABLE

-- A2. session.add() + commit()  →  INSERT … RETURNING
-- ---------------------------------------------------
-- Python:
--   sales = Department(name="Sales")
--   session.add_all([Employee(name="Asha", salary=72000, department=sales),
--                    Employee(name="Divya", salary=61000,
--                    department=sales)])
--   session.commit()
-- SQLAlchemy sends (inside one transaction):

BEGIN;
-- Result:
--   BEGIN

INSERT INTO orm_departments (name) VALUES ('Sales') RETURNING dept_id;
-- Result:
--    dept_id
--   ---------
--          1
--   (1 row)

INSERT INTO orm_employees (name, salary, dept_id) VALUES ('Asha', 72000, 1), ('Divya', 61000, 1) RETURNING emp_id;
-- Result:
--    emp_id
--   --------
--         1
--         2
--   (2 rows)

INSERT INTO orm_departments (name) VALUES ('IT') RETURNING dept_id;
-- Result:
--    dept_id
--   ---------
--          2
--   (1 row)

INSERT INTO orm_employees (name, salary, dept_id) VALUES ('Ravi', 48000, 2), ('Meena', 40000, NULL) RETURNING emp_id;
-- Result:
--    emp_id
--   --------
--         3
--         4
--   (2 rows)

COMMIT;
-- Result:
--   COMMIT

-- A3. select() → SELECT
-- ---------------------
-- Python:
--   stmt = select(Employee).where(Employee.salary >
--   45000).order_by(Employee.salary.desc())
--   for emp in session.scalars(stmt): print(emp.name, emp.salary)
-- Generated SQL:

SELECT orm_employees.emp_id, orm_employees.name, orm_employees.salary, orm_employees.dept_id FROM orm_employees WHERE orm_employees.salary > 45000 ORDER BY orm_employees.salary DESC;
-- Result:
--    emp_id |  name | salary | dept_id
--   --------+-------+--------+---------
--         1 | Asha  |  72000 |       1
--         2 | Divya |  61000 |       1
--         3 | Ravi  |  48000 |       2
--   (3 rows)

-- A4. relationship() → JOIN
-- -------------------------
-- Python:  emp.department.name   or   [e.name for e in sales.employees]
-- SQLAlchemy loads related rows with SQL like:

SELECT e.name, d.name AS department FROM orm_employees e LEFT JOIN orm_departments d ON d.dept_id = e.dept_id ORDER BY e.emp_id;
-- Result:
--     name | department
--   -------+------------
--    Asha  | Sales     
--    Divya | Sales     
--    Ravi  | IT        
--    Meena | NULL      
--   (4 rows)

-- A5. Changing attributes → UPDATE, session.delete() → DELETE
-- -----------------------------------------------------------
-- Python:
--   ravi = session.get(Employee, 3); ravi.salary = 52800
--   session.delete(session.get(Employee, 4)); session.commit()
-- Generated SQL:

BEGIN;
-- Result:
--   BEGIN

UPDATE orm_employees SET salary = 52800 WHERE orm_employees.emp_id = 3;
-- Result:
--   UPDATE 1

DELETE FROM orm_employees WHERE orm_employees.emp_id = 4;
-- Result:
--   DELETE 1

COMMIT;
-- Result:
--   COMMIT

SELECT * FROM orm_employees ORDER BY emp_id;
-- Result:
--    emp_id |  name | salary | dept_id
--   --------+-------+--------+---------
--         1 | Asha  |  72000 |       1
--         2 | Divya |  61000 |       1
--         3 | Ravi  |  52800 |       2
--   (3 rows)

-- A6. Engine URLs
-- ---------------
-- SQLite:      create_engine("sqlite:///company.db")
-- PostgreSQL:  create_engine("postgresql+psycopg://college_app:change-
-- me@localhost:5432/upsynz_sql")
-- Tip: create_engine(url, echo=True) prints every SQL statement SQLAlchemy
-- sends — compare it with this file.

SELECT 'postgresql+psycopg://user:password@localhost:' || inet_server_port() || '/' || current_database() AS engine_url_pattern;
-- Result:
--                         engine_url_pattern                     
--   --------------------------------------------------------------
--    postgresql+psycopg://user:password@localhost:5432/upsynz_sql
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Write the SQL equivalent of:
-- session.scalars(select(Employee).where(Employee.name == 'Asha')).one()
-- Solution:
SELECT emp_id, name, salary, dept_id FROM orm_employees WHERE name = 'Asha';
-- Result:
--    emp_id | name | salary | dept_id
--   --------+------+--------+---------
--         1 | Asha |  72000 |       1
--   (1 row)

-- Exercise 2
-- Write the SQL equivalent of each department's total payroll from looping
-- over department.employees.
-- Solution:
SELECT d.name, COALESCE(SUM(e.salary), 0) AS payroll FROM orm_departments d LEFT JOIN orm_employees e ON e.dept_id = d.dept_id GROUP BY d.dept_id, d.name ORDER BY d.dept_id;
-- Result:
--     name | payroll
--   -------+---------
--    Sales |  133000
--    IT    |   52800
--   (2 rows)

-- Exercise 3
-- Create the table a Course model (code PK, title, credits default 3) would
-- produce, and insert two courses.
-- Solution:
DROP TABLE IF EXISTS orm_courses;
-- Result:
--   NOTICE:  table "orm_courses" does not exist, skipping
--   DROP TABLE
CREATE TABLE orm_courses (code VARCHAR(10) PRIMARY KEY, title VARCHAR NOT NULL, credits INTEGER NOT NULL DEFAULT 3);
-- Result:
--   CREATE TABLE
INSERT INTO orm_courses (code, title) VALUES ('PY101', 'Python Basics');
-- Result:
--   INSERT 0 1
INSERT INTO orm_courses VALUES ('DB201', 'Databases', 4);
-- Result:
--   INSERT 0 1
SELECT * FROM orm_courses;
-- Result:
--     code |     title     | credits
--   -------+---------------+---------
--    PY101 | Python Basics |       3
--    DB201 | Databases     |       4
--   (2 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What does an ORM map?
-- Answer: Classes ↔ tables, objects ↔ rows, attributes ↔ columns.
--
-- Q2. What is the engine?
-- Answer: The object holding the database URL and connections.
--
-- Q3. What does session.commit() do?
-- Answer: Writes all pending additions, changes and deletions in one
-- transaction.
--
-- Q4. Engine URL for PostgreSQL with psycopg?
-- Answer: postgresql+psycopg://user:pass@localhost:5432/dbname
--
-- Q5. How do you query objects in SQLAlchemy 2.x?
-- Answer: session.scalars(select(Model).where(...)).
--
-- ==========================================================================
--  SUMMARY
--   • Engine = connection URL; text() runs raw SQL.
--   • Models: DeclarativeBase, Mapped, mapped_column.
--   • Session: add, change, delete, commit.
--   • select() builds queries; relationship() links objects.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
