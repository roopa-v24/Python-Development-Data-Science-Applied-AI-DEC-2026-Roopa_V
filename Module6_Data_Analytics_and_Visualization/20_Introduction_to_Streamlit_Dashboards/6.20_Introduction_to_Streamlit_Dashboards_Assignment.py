"""
Unit 6.20 — Introduction to Streamlit Dashboards
ASSIGNMENT
Upsynz · An initiative by Xoptooz · Module 6: Data Analytics and Visualization · Week 6

Name: ______________________   Roll No.: __________   Date: __________

Instructions
  • Answer Section A in the comment lines below each question.
  • Build Sections B and C in this file. Run it with:
        streamlit run 6.20_Introduction_to_Streamlit_Dashboards_Assignment.py
  • Keep the 00_Data folder next to this file or one level above it.
  • Submit this .py file and one screenshot of your finished dashboard.
"""
from pathlib import Path

import pandas as pd
import streamlit as st

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)

st.set_page_config(page_title="My Dashboard", layout="wide")
st.title("My Upsynz Retail Dashboard")

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================
# A1. What is Streamlit? How is it different from a Jupyter notebook?
# Your answer:
#
# A2. Explain what happens when a user changes a widget in a Streamlit app.
# Your answer:
#
# A3. What does @st.cache_data do, and why is it important?
# Your answer:
#
# A4. Name six Streamlit commands and what each displays.
# Your answer:
#
# A5. How do st.columns, st.tabs and st.sidebar help organise a dashboard?
# Your answer:
#
# A6. List five principles of good dashboard design.
# Your answer:
#

# ============================================================================
# SECTION B — BUILD THE DASHBOARD (write your code under each task)
# ============================================================================
# B1. Write a cached function that loads sales_2025.csv with order_date as a date.

# B2. Add sidebar filters for region and payment mode (multiselect).

# B3. Filter the data and keep delivered orders for revenue KPIs.

# B4. Show four KPI cards with st.metric: revenue, profit, orders and average order value.

# B5. Add a line chart of monthly delivered revenue.

# B6. Add a bar chart of revenue by category.

# B7. Show the top 10 customers by revenue in a table.

# B8. Add a download button for the filtered data.

# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================
# C1. Add a "Targets" tab that reads targets_2025.json, shows each region's annual
#     target, actual revenue and achievement % in a table, highlights regions
#     below 97% with st.warning, and draws actual vs target as a Matplotlib
#     grouped bar chart shown with st.pyplot.

# ============================================================================
# © 2026 Upsynz. All rights reserved.
