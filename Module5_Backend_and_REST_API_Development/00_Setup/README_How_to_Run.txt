UPSYNZ · MODULE 5 · BACKEND DEVELOPMENT AND REST API DEVELOPMENT — HOW TO USE THE FILES
=======================================================================================

1. ONE-TIME SETUP
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r requirements.txt

   For Units 5.13 onwards: in pgAdmin create a database named  upsynz_api.
   The files connect with:  postgresql+psycopg://postgres:postgres@localhost:5432/upsynz_api
   If your password differs, set the DATABASE_URL environment variable, e.g. (PowerShell)
     $env:DATABASE_URL="postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/upsynz_api"
   No PostgreSQL yet?  DATABASE_URL=sqlite:///./practice.db  works too.

2. CLASSWORK FILES  (5.x_..._Classwork.py)
   python 5.x_..._Classwork.py          start the API, then open http://127.0.0.1:8000/docs
   python 5.x_..._Classwork.py demo     call every endpoint and print the responses
   Each file has Part A (guided examples), Part B (exercises with solutions),
   Part C (quick check) and the expected demo output at the bottom.
   Extra modes:  5.3 → "client"   5.4 → "https"   5.18 → "postman"

3. ASSIGNMENT FILES  (5.x_..._Assignment.py)
   Answer Section A in comments; write code for Sections B and C on the provided app.
   Run with  python <file>  and test in /docs. Submit the .py file.

4. UNIT 5.18 — POSTMAN
   Import Upsynz_Course_API.postman_collection.json and Upsynz_Local.postman_environment.json,
   start the 5.18 classwork API, select the "Upsynz Local" environment and run the collection.

5. UNIT 5.20 — PROJECT
   5.20_Classwork_Project is a complete multi-file project — see its README.md.
