UPSYNZ · MODULE 8 · ML PROJECTS AND MODEL EVALUATION — HOW TO USE THE FILES
==========================================================================

1. SETUP (once)
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r 00_Setup/requirements.txt
   jupyter notebook

2. REAL DATASETS — 00_Data
   titanic.csv              891 Titanic passengers (1912) → Survived           classification
   california_housing.csv   20,640 California census districts (1990)
                            → median_house_value (USD, capped at $500,001)     regression
   breast_cancer.csv        569 tumour samples, 30 measurements → benign (1/0)  classification
                            (scikit-learn's Wisconsin breast cancer dataset)
   diabetes.csv             442 patients, 10 measurements → progression         regression
                            (scikit-learn's diabetes dataset, unscaled)
   Keep 00_Data in the module folder: notebooks and apps look for it next to themselves or one level up.

3. NOTEBOOKS (8.1–8.18, 8.20)
   *_Classwork.ipynb   guided examples, exercises with solutions, quick check — already executed.
                       Kernel → Restart & Run All reproduces the results (random_state=42).
                       8.13 (grid searches) takes about 2–3 minutes; most others under a minute.
   *_Assignment.ipynb  questions only.
   Some notebooks save files into their own folder (models, CSVs, MODEL_CARD.md) — expected.

4. UNIT 8.18 — COMMAND-LINE TOOL
   Run the 8.18 classwork notebook first (it creates house_value_model.joblib), then:
     python predict_house_value.py --income 6.5 --ocean "NEAR BAY" --lat 37.85 --lon -122.25
     python predict_house_value.py --batch new_districts.csv

5. UNIT 8.19 — STREAMLIT APP
   cd 19_ML_Model_Integration_with_Streamlit
   streamlit run 8.19_ML_Model_Integration_with_Streamlit_Classwork.py
   The first run trains the model (~10 s) and saves it; later runs load it instantly.
   The assignment file is a runnable starter for a Titanic survival app.

Results were produced with scikit-learn 1.9 and pandas 3. scikit-learn 1.4+ is needed
(root_mean_squared_error, l1_ratio-based L1 penalty in logistic regression).
