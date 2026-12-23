-- =============================================================================
--  Upsynz · Module 4 · SAMPLE DATABASE (SQLite version)
--  Same data as the PostgreSQL script, for practising in SQLite (Unit 4.3) with
--  DB Browser for SQLite or the sqlite3 command-line tool:
--      sqlite3 company.db < 00_company_database_sqlite.sql
--  The classwork and assignment files are written for PostgreSQL.
-- =============================================================================
PRAGMA foreign_keys = ON;
DROP TABLE IF EXISTS order_items; DROP TABLE IF EXISTS orders; DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers; DROP TABLE IF EXISTS employees; DROP TABLE IF EXISTS departments;
DROP TABLE IF EXISTS accounts;
CREATE TABLE departments (
    dept_id   INTEGER PRIMARY KEY,
    name      TEXT NOT NULL UNIQUE,
    building  TEXT
);
CREATE TABLE employees (
    emp_id     INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    dept_id    INTEGER REFERENCES departments(dept_id) ON DELETE SET NULL,
    salary     INTEGER CHECK (salary > 0),
    city       TEXT,
    hire_date  TEXT,
    manager_id INTEGER REFERENCES employees(emp_id)
);
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    city        TEXT,
    email       TEXT UNIQUE,
    phone       TEXT
);
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    sku        TEXT UNIQUE NOT NULL,
    name       TEXT NOT NULL,
    category   TEXT,
    price      NUMERIC NOT NULL CHECK (price >= 0)
);
CREATE TABLE orders (
    order_id    INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    emp_id      INTEGER REFERENCES employees(emp_id),
    order_date  TEXT NOT NULL,
    total       NUMERIC NOT NULL,
    status      TEXT DEFAULT 'pending'
);
CREATE TABLE order_items (
    order_id   INTEGER REFERENCES orders(order_id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES products(product_id),
    qty        INTEGER NOT NULL CHECK (qty > 0),
    PRIMARY KEY (order_id, product_id)
);
CREATE TABLE accounts (
    id      INTEGER PRIMARY KEY,
    owner   TEXT NOT NULL,
    balance NUMERIC NOT NULL CHECK (balance >= 0)
);

INSERT INTO departments VALUES (1,'Sales','A'), (2,'IT','B'), (3,'HR','A'), (4,'Research','C');
INSERT INTO employees VALUES
 (1,'Asha',1,72000,'Chennai','2019-04-01',NULL), (2,'Ravi',2,48000,'Madurai','2021-07-15',1),
 (3,'Divya',1,61000,'Chennai','2020-01-10',1),   (4,'Kavin',3,36000,'Salem','2023-03-01',1),
 (5,'Meena',NULL,40000,'Madurai','2022-11-20',1),(6,'Arun',1,45000,'Coimbatore','2024-02-05',3),
 (7,'Priya',2,46000,'Chennai','2022-06-30',2),   (8,'Karthik',3,70000,'Salem','2018-09-12',1);
INSERT INTO customers VALUES
 (1,'Asha Traders','Chennai','asha@traders.in','9876543210'),
 (2,'Ravi Stores','Madurai','ravi@stores.in',NULL),
 (3,'Divya Mart','Coimbatore','divya@mart.in','9123456780'),
 (4,'Kumar & Sons','Salem','kumar@sons.in','9988776655'),
 (5,'Lakshmi Textiles','Chennai','lakshmi@tex.in',NULL),
 (6,'New Age Books','Trichy','books@newage.in','9090909090');
INSERT INTO products VALUES
 (1,'PEN-01','Blue pen','Stationery',12), (2,'NB-01','Notebook','Stationery',45),
 (3,'BAG-01','School bag','Bags',699),    (4,'CALC-01','Calculator','Electronics',520),
 (5,'LAMP-01','Desk lamp','Electronics',899);
INSERT INTO orders VALUES
 (101,1,1,'2026-05-28',1250,'delivered'), (102,2,3,'2026-06-01',640,'delivered'),
 (103,1,6,'2026-06-03',3890,'delivered'), (104,3,1,'2026-06-05',720,'shipped'),
 (105,4,3,'2026-06-07',150,'cancelled'),  (106,1,7,'2026-06-10',2100,'delivered'),
 (107,5,6,'2026-06-12',5600,'delivered'), (108,2,1,'2026-06-14',980,'pending'),
 (109,3,3,'2026-06-18',4300,'delivered'), (110,5,2,'2026-06-20',275,'shipped');
INSERT INTO order_items VALUES
 (101,1,20),(101,2,10),(102,2,14),(103,3,5),(103,4,1),(104,4,1),(104,2,4),(105,1,12),
 (106,3,3),(107,3,8),(108,2,20),(108,1,6),(109,4,8),(110,2,5),(110,1,4);
INSERT INTO accounts VALUES (1,'Asha',5000), (2,'Ravi',3000), (3,'Divya',1000);
