UPSYNZ · MODULE 4 · SQL AND DATABASE MANAGEMENT — HOW TO USE THE SQL FILES
==========================================================================

1. ONE-TIME SETUP
   - Install PostgreSQL and pgAdmin (Unit 4.4).
   - In pgAdmin: Servers > PostgreSQL > Databases > right-click > Create > Database...
     Name it  upsynz_sql  and click Save.

2. BEFORE EVERY UNIT
   - Open the Query Tool on upsynz_sql.
   - Open 00_company_database_postgresql.sql and press F5 (Execute script).
     This resets the practice database (it deletes everything in its public schema).

3. CLASSWORK FILES  (4.x_..._Classwork.sql)
   - Open the file in the Query Tool.
   - Highlight ONE statement at a time and press F5.
   - Compare your output with the "-- Result:" comment under each statement.
   - "-- Expected error:" statements are supposed to fail — read the message.
   - Part B: try each exercise yourself before reading the solution.
   - psql alternative:  psql -U postgres -d upsynz_sql -f <file>.sql

4. ASSIGNMENT FILES  (4.x_..._Assignment.sql)
   - Section A: answer in comments (lines starting with --).
   - Sections B and C: write your SQL under each question and run it.
   - Submit the completed .sql file.

5. SQLITE
   - 00_company_database_sqlite.sql creates the same data in SQLite (Unit 4.3).
     Example:  sqlite3 company.db < 00_company_database_sqlite.sql

All expected results were produced on PostgreSQL 16; values such as version numbers,
sizes and dates may differ slightly on your computer.
