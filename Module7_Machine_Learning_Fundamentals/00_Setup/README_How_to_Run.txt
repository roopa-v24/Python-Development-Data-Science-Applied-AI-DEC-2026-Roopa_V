UPSYNZ · MODULE 7 · MACHINE LEARNING FUNDAMENTALS — HOW TO USE THE FILES
=======================================================================

1. SETUP (once)
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r 00_Setup/requirements.txt
   jupyter notebook

2. DATASETS — 00_Data (generated for this course; patterns are realistic but synthetic)
   study_hours.csv          60 students: hours studied, attendance → marks        (simple regression)
   house_prices.csv         1,200 flats in 5 cities → price_lakh                  (regression)
   house_prices_raw.csv     same flats with missing values                        (cleaning, imputation)
   subscriber_churn.csv     2,000 learning-platform subscribers → churned (0/1)    (classification)
   customer_segments.csv    300 customers: income, spending score, age, visits    (clustering)
   Keep 00_Data in the module folder: notebooks look for it next to themselves or one level up.

3. NOTEBOOKS (every unit)
   *_Classwork.ipynb   Part A guided examples, Part B exercises with solutions, Part C quick check.
                       Already executed — all outputs and charts are visible. Kernel → Restart & Run All
                       reproduces them (random_state=42 everywhere).
   *_Assignment.ipynb  Questions only: concepts (A), hands-on tasks (B), challenge (C).

4. NOTES
   • Results were produced with scikit-learn 1.9 and pandas 3. Older versions (scikit-learn ≥ 1.2,
     pandas ≥ 2.0) work; tiny numeric differences are possible.
   • Some notebooks save files (e.g. churn_model.joblib) into their own folder — that is expected.
