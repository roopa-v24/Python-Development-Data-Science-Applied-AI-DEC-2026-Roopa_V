UPSYNZ · MODULE 6 · DATA ANALYTICS AND VISUALIZATION — HOW TO USE THE FILES
==========================================================================

1. SETUP (once)
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r 00_Setup/requirements.txt

2. DATASET — 00_Data (Upsynz Retail 2025, generated for this course)
   sales_2025.csv            2,400 orders with customer, product, revenue, profit (clean, flat)
   orders.csv / customers.csv / products.csv   the same data as three related tables (Unit 6.14)
   sales_raw.csv             332 messy rows: missing values, duplicates, text prices, mixed dates (6.11–6.12)
   upsynz_retail_2025.xlsx   Sales, Products and Customers sheets (Unit 6.9)
   targets_2025.json         nested monthly revenue targets per region (Units 6.9, 6.19)
   Keep 00_Data in the module folder: every notebook looks for it next to itself or one level up.

3. NOTEBOOKS (Units 6.1–6.19)
   jupyter notebook            then open a unit folder
   *_Classwork.ipynb   Part A guided examples, Part B exercises with solutions, Part C quick check.
                       Already run, so all tables and charts are visible; Kernel → Restart & Run All
                       reproduces every result.
   *_Assignment.ipynb  Questions only. Students answer, run, and submit with outputs.

4. STREAMLIT (Unit 6.20)
   cd 20_Introduction_to_Streamlit_Dashboards
   streamlit run 6.20_Introduction_to_Streamlit_Dashboards_Classwork.py
   Opens http://localhost:8501. The assignment file is also a runnable Streamlit starter.

Results were produced with pandas 3; pandas 2 also works (date dtypes display as [ns]
instead of [us], and text columns as object instead of str).
