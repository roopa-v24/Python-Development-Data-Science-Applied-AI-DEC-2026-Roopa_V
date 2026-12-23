"""
Unit 8.19 — ML Model Integration with Streamlit
ASSIGNMENT
Upsynz · An initiative by Xoptooz · Module 8: Machine Learning Projects and Model Evaluation · Week 8

Name: ______________________   Roll No.: __________   Date: __________

Instructions
  • Answer Section A in the comment lines below each question.
  • Build Sections B and C in this file and run it with:
        streamlit run 8.19_ML_Model_Integration_with_Streamlit_Assignment.py
  • Keep the 00_Data folder next to this file or one level above it.
  • Submit this .py file and two screenshots of your working app.
"""
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)

st.set_page_config(page_title="Titanic Survival Predictor", layout="wide")
st.title("Titanic Survival Predictor")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================
# A1. What is the difference between @st.cache_data and @st.cache_resource?
# Your answer:
#
# A2. Why should a Streamlit app load a saved pipeline rather than retrain on every rerun?
# Your answer:
#
# A3. Why must the app build exactly the same feature columns the model was trained on?
# Your answer:
#
# A4. What information should a prediction app show besides the prediction itself?
# Your answer:
#
# A5. What are the risks of loading a .joblib file you did not create?
# Your answer:
#
# A6. How would you handle a scikit-learn version mismatch between training and the app?
# Your answer:
#

# ============================================================================
# SECTION B — BUILD THE APP (write your code under each task)
# ============================================================================
# B1. Write a function that trains a Titanic pipeline (engineered features: Title,
#     FamilySize, IsAlone, HasCabin + logistic regression) and saves it with joblib
#     plus a metadata JSON with test accuracy, recall and ROC-AUC.

# B2. Load the model once with @st.cache_resource (train it if the file is missing).

# B3. Build an input form: class, sex, age, fare, siblings/spouses, parents/children,
#     port of embarkation, title and whether a cabin was recorded.

# B4. On submit, build a one-row DataFrame and show the survival probability with st.metric.

# B5. Show the model's test accuracy and recall from the metadata next to the prediction.

# B6. Add a bar chart showing how the probability changes across the three ticket classes
#     for the same passenger.

# B7. Add a batch tab: upload a CSV of passengers, predict probabilities, offer a download.

# B8. Add an "About this model" tab with intended use and limitations.

# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================
# C1. Add a threshold slider (0.1–0.9). Show the predicted label at that threshold and,
#     using the test set saved during training, display the confusion matrix and the
#     precision/recall the chosen threshold would give.

# ============================================================================
# © 2026 Upsynz. All rights reserved.
