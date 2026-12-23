"""
Unit 6.20 — Introduction to Streamlit Dashboards
CLASSWORK (complete, commented dashboard with solutions)
Upsynz · An initiative by Xoptooz · Module 6: Data Analytics and Visualization · Week 6

Learning objectives
  • Build a Streamlit app from a Python script
  • Load data efficiently with @st.cache_data
  • Filter data with sidebar widgets and show KPIs with st.metric
  • Combine built-in charts, Matplotlib, tables, tabs and a download button

How to run
  1. pip install streamlit pandas matplotlib
  2. Keep the 00_Data folder next to this file or one level above it.
  3. In a terminal, in this folder:
        streamlit run 6.20_Introduction_to_Streamlit_Dashboards_Classwork.py
  4. Your browser opens http://localhost:8501. Change a filter and watch everything update.
     Edit this file, save, and click "Rerun" (top right) to see changes.

How Streamlit works: the WHOLE script runs from top to bottom every time a user
changes a widget. That's why slow work (reading files) is cached.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# =============================================================================
# PART A — GUIDED EXAMPLE: a sales dashboard, built section by section
# =============================================================================

# A1. Page settings — must be the first Streamlit command.
st.set_page_config(page_title="Upsynz Sales Dashboard", page_icon="📊", layout="wide")

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)


# A2. Cached data loading: runs once, then reuses the result on every rerun.
@st.cache_data
def load_sales() -> pd.DataFrame:
    df = pd.read_csv(DATA / "sales_2025.csv", parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
    return df


@st.cache_data
def load_targets() -> pd.DataFrame:
    import json
    with open(DATA / "targets_2025.json") as f:
        raw = json.load(f)
    return pd.json_normalize(raw["regions"], record_path="monthly_targets", meta=["region", "manager"])


if DATA is None:
    st.error("Data folder not found. Put the 00_Data folder next to this file (or one level above).")
    st.stop()

sales = load_sales()
targets = load_targets()

# A3. Title and caption
st.title("📊 Upsynz Retail — Sales Dashboard 2025")
st.caption("Source: sales_2025.csv and targets_2025.json · Revenue and profit count delivered orders only.")

# A4. Sidebar filters (widgets return the user's choice)
st.sidebar.header("Filters")
all_regions = sorted(sales["region"].unique())
all_categories = sorted(sales["category"].unique())
regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)
segment = st.sidebar.selectbox("Customer segment", ["All"] + sorted(sales["segment"].unique()))
start, end = st.sidebar.date_input(
    "Order date range",
    value=(sales["order_date"].min().date(), sales["order_date"].max().date()),
    min_value=sales["order_date"].min().date(),
    max_value=sales["order_date"].max().date(),
)

# A5. Apply the filters with ordinary pandas
mask = (sales["region"].isin(regions) & sales["category"].isin(categories)
        & sales["order_date"].between(pd.Timestamp(start), pd.Timestamp(end)))
if segment != "All":
    mask &= sales["segment"] == segment
filtered = sales[mask]
delivered = filtered[filtered["status"] == "Delivered"]

if delivered.empty:
    st.warning("No delivered orders match these filters. Widen your selection.")
    st.stop()

# A6. KPI cards in a row of columns
revenue = delivered["revenue"].sum()
profit = delivered["profit"].sum()
orders = delivered["order_id"].nunique()
target = targets[targets["region"].isin(regions)]["target_revenue"].sum()
full_year_regions = segment == "All" and set(categories) == set(all_categories) and \
    (start, end) == (sales["order_date"].min().date(), sales["order_date"].max().date())

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Revenue", f"₹{revenue / 1e5:,.1f} L",
          delta=f"{(revenue / target - 1) * 100:+.1f}% vs target" if full_year_regions and target else None)
k2.metric("Profit", f"₹{profit / 1e5:,.1f} L")
k3.metric("Margin", f"{profit / revenue:.1%}")
k4.metric("Orders", f"{orders:,}")
k5.metric("Avg order value", f"₹{revenue / orders:,.0f}")

# A7. Tabs organise the page
tab_trend, tab_breakdown, tab_detail = st.tabs(["📈 Trends", "🧩 Breakdown", "📋 Orders"])

with tab_trend:
    left, right = st.columns(2)
    monthly = delivered.groupby("month")["revenue"].sum()
    left.subheader("Monthly revenue")
    left.line_chart(monthly, y_label="₹")
    right.subheader("Orders per month")
    right.bar_chart(delivered.groupby("month")["order_id"].count(), y_label="Orders")

with tab_breakdown:
    left, right = st.columns(2)
    left.subheader("Revenue by category")
    left.bar_chart(delivered.groupby("category")["revenue"].sum().sort_values(ascending=False))

    # A8. Any Matplotlib figure can be shown with st.pyplot
    right.subheader("Payment mode mix")
    pay = filtered["payment_mode"].value_counts()
    fig, ax = plt.subplots(figsize=(4.5, 4.5))
    ax.pie(pay.values, labels=pay.index, autopct="%1.0f%%", startangle=90, wedgeprops=dict(width=0.45))
    right.pyplot(fig)
    plt.close(fig)

    st.subheader("Revenue by region and category (₹ lakh)")
    pivot = (delivered.pivot_table(index="region", columns="category", values="revenue",
                                   aggfunc="sum", fill_value=0) / 1e5).round(1)
    st.dataframe(pivot)

with tab_detail:
    st.subheader("Top 10 orders")
    top = delivered.nlargest(10, "revenue")[["order_id", "order_date", "customer_name", "city",
                                              "product_name", "quantity", "revenue"]]
    st.dataframe(top, hide_index=True)

    # A9. Let users download exactly what they filtered
    st.download_button("⬇️ Download filtered orders (CSV)", filtered.to_csv(index=False).encode("utf-8"),
                       file_name="filtered_orders.csv", mime="text/csv")

# =============================================================================
# PART B — PRACTICE EXERCISES (solutions are implemented above)
# =============================================================================
# Exercise 1: Add a segment filter.                     → selectbox in A4, used in A5
# Exercise 2: Add a date-range filter.                  → date_input in A4
# Exercise 3: Show the margin as a KPI card.            → k3 in A6
# Exercise 4: Show revenue vs target as a metric delta. → k1 delta in A6 (full year, all segments)
# Exercise 5: Show a Matplotlib chart.                  → pie chart in A8
# Exercise 6: Add a CSV download of the filtered data.  → download_button in A9
# Exercise 7: Handle "no data" gracefully.              → st.warning + st.stop() after A5
#
# =============================================================================
# PART C — QUICK CHECK (answers below each question)
# =============================================================================
# Q1. How do you run a Streamlit app?
#     Answer: streamlit run app.py   → opens http://localhost:8501
# Q2. What happens when a user changes a widget?
#     Answer: the whole script reruns from top to bottom with the new value.
# Q3. Why use @st.cache_data?
#     Answer: so slow work (like reading files) runs once and is reused on reruns.
# Q4. Which command shows a KPI card with a change indicator?
#     Answer: st.metric(label, value, delta).
# Q5. How do you show a Matplotlib figure?
#     Answer: st.pyplot(fig).
#
# SUMMARY
#   • Streamlit turns a Python script into a web app.
#   • Widgets in st.sidebar filter data; pandas does the filtering.
#   • st.metric for KPIs; st.line_chart / st.bar_chart / st.pyplot for charts; st.dataframe for tables.
#   • Cache data loading; organise with columns and tabs; share via Streamlit Community Cloud.
# © 2026 Upsynz. All rights reserved.
