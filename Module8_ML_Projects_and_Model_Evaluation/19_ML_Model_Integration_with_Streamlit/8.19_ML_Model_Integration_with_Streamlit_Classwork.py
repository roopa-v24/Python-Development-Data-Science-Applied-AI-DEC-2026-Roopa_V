"""
Unit 8.19 — ML Model Integration with Streamlit
CLASSWORK (complete, commented prediction app with solutions)
Upsynz · An initiative by Xoptooz · Module 8: Machine Learning Projects and Model Evaluation · Week 8

Learning objectives
  • Load (or build) a saved scikit-learn pipeline once with @st.cache_resource
  • Collect inputs with a form and predict on submit
  • Explain predictions: typical error, warnings, sensitivity, context
  • Score uploaded CSV files and offer the results for download

How to run
  1. pip install streamlit scikit-learn pandas matplotlib joblib
  2. Keep the 00_Data folder next to this file or one level above it.
  3. streamlit run 8.19_ML_Model_Integration_with_Streamlit_Classwork.py
  4. The first run trains the model (about 10 seconds) and saves
     house_value_model.joblib + house_value_model.json next to this file.
     Later runs simply load it.
"""
import datetime
import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# =============================================================================
# PART A — GUIDED EXAMPLE
# =============================================================================

st.set_page_config(page_title="House Value Estimator", page_icon="🏠", layout="wide")

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)
MODEL_PATH, META_PATH = HERE / "house_value_model.joblib", HERE / "house_value_model.json"
NUM = ["longitude", "latitude", "housing_median_age", "total_rooms", "total_bedrooms",
       "population", "households", "median_income"]
CAT = ["ocean_proximity"]
OCEAN = ["<1H OCEAN", "INLAND", "NEAR OCEAN", "NEAR BAY", "ISLAND"]


# A1. Data is cached with cache_data (a DataFrame) ...
@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA / "california_housing.csv")


# A2. ... and the model with cache_resource (an object shared by every session).
def train_and_save(df: pd.DataFrame):
    X, y = df[NUM + CAT], df["median_house_value"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
    prep = ColumnTransformer([
        ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)])
    model = Pipeline([("prep", prep),
                      ("model", RandomForestRegressor(n_estimators=100, min_samples_leaf=3, max_depth=20,
                                                      random_state=42, n_jobs=-1))]).fit(X_tr, y_tr)
    pred = model.predict(X_te)
    meta = {"model_name": "california_house_value", "version": "1.0.0",
            "trained_on": datetime.date.today().isoformat(), "sklearn_version": sklearn.__version__,
            "features": NUM + CAT, "test_rows": len(X_te),
            "test_metrics": {"mae": round(float(mean_absolute_error(y_te, pred))),
                             "r2": round(float(r2_score(y_te, pred)), 3)}}
    joblib.dump(model, MODEL_PATH, compress=3)
    META_PATH.write_text(json.dumps(meta, indent=2))
    return model, meta


@st.cache_resource(show_spinner="Loading the model (training it on first run)…")
def get_model():
    if MODEL_PATH.exists() and META_PATH.exists():
        meta = json.loads(META_PATH.read_text())
        if meta.get("sklearn_version") == sklearn.__version__:      # retrain if versions differ
            return joblib.load(MODEL_PATH), meta
    return train_and_save(load_data())


if DATA is None:
    st.error("Data folder not found — keep 00_Data next to this file or one level above it.")
    st.stop()

housing = load_data()
model, meta = get_model()
MAE = meta["test_metrics"]["mae"]

st.title("🏠 California House Value Estimator")
st.caption(f"Random forest pipeline · test MAE ${MAE:,} · R² {meta['test_metrics']['r2']} · "
           "1990 census data — for learning, not real valuations.")


# A3. Turning friendly inputs into the 9 columns the model was trained on.
def build_row(income, age, ocean, rooms_per_household, people_per_household, households, lat, lon):
    total_rooms = rooms_per_household * households
    return pd.DataFrame([{
        "longitude": lon, "latitude": lat, "housing_median_age": age,
        "total_rooms": total_rooms, "total_bedrooms": total_rooms * 0.21,
        "population": people_per_household * households, "households": households,
        "median_income": income, "ocean_proximity": ocean}])


tab_single, tab_batch, tab_about = st.tabs(["🔮 Estimate a district", "📄 Batch scoring", "ℹ️ About the model"])

with tab_single:
    # A4. A form: predict only when the user clicks the button.
    with st.form("district"):
        c1, c2, c3 = st.columns(3)
        income = c1.slider("Median income (tens of $1,000)", 0.5, 15.0, 3.9, 0.1)
        age = c2.slider("Median house age (years)", 1, 52, 28)
        ocean = c3.selectbox("Ocean proximity", OCEAN[:4])
        rooms = c1.number_input("Rooms per household", 1.0, 15.0, 5.4, 0.1)
        people = c2.number_input("People per household", 1.0, 8.0, 2.9, 0.1)
        households = c3.number_input("Households in district", 50, 5000, 450, 10)
        lat = c1.number_input("Latitude", 32.5, 42.0, 34.05, 0.01)
        lon = c2.number_input("Longitude", -124.4, -114.3, -118.25, 0.01)
        submitted = st.form_submit_button("Estimate value", type="primary")

    row = build_row(income, age, ocean, rooms, people, households, lat, lon)
    value = float(model.predict(row)[0])

    # A5. Explain the result: headline, typical error, warnings.
    m1, m2, m3 = st.columns(3)
    m1.metric("Estimated median house value", f"${value:,.0f}")
    m2.metric("Typical error (test MAE)", f"± ${MAE:,}")
    m3.metric("Districts in data with similar income",
              f"{((housing['median_income'] - income).abs() < 0.5).sum():,}")
    if value > 480_000:
        st.warning("Near the dataset's $500,001 cap — the true value may be higher than the model can predict.")
    if income > 12:
        st.info("Very few districts have income this high; the estimate is less reliable.")

    left, right = st.columns(2)
    # A6. Sensitivity: how the estimate changes with income (all else fixed).
    incomes = np.linspace(0.5, 15, 30)
    curve = model.predict(pd.concat([build_row(i, age, ocean, rooms, people, households, lat, lon) for i in incomes]))
    left.subheader("How income changes the estimate")
    left.line_chart(pd.DataFrame({"median income ($10k)": incomes, "estimated value ($)": curve})
                    .set_index("median income ($10k)"))

    # A7. Context: where the district sits among training districts.
    right.subheader("Location among 1990 districts")
    fig, ax = plt.subplots(figsize=(5, 4.6))
    sample = housing.sample(3000, random_state=1)
    sc = ax.scatter(sample["longitude"], sample["latitude"], c=sample["median_house_value"], s=4, cmap="viridis", alpha=0.6)
    ax.scatter([lon], [lat], c="red", s=160, marker="*", edgecolors="white", label="your district")
    ax.set_xlabel("longitude"); ax.set_ylabel("latitude"); ax.legend(loc="upper right")
    fig.colorbar(sc, ax=ax, label="median value ($)")
    right.pyplot(fig)
    plt.close(fig)

with tab_batch:
    # A8. Batch scoring: upload a CSV with the 9 input columns, download predictions.
    st.write("Upload a CSV with these columns:", ", ".join(NUM + CAT))
    template = housing[NUM + CAT].sample(5, random_state=7)
    st.download_button("Download a template CSV", template.to_csv(index=False).encode(), "districts_template.csv")
    up = st.file_uploader("Districts CSV", type="csv")
    if up is not None:
        df = pd.read_csv(up)
        missing = set(NUM + CAT) - set(df.columns)
        if missing:
            st.error(f"Missing columns: {sorted(missing)}")
        else:
            df["predicted_value"] = model.predict(df[NUM + CAT]).round(-2)
            st.success(f"Scored {len(df):,} districts.")
            st.dataframe(df.head(50))
            st.download_button("Download predictions", df.to_csv(index=False).encode(), "predictions.csv")

with tab_about:
    # A9. A short model card inside the app.
    st.subheader("About this model")
    st.markdown(f"""
- **Model:** random forest regressor (100 trees, max depth 20, min 3 samples per leaf) in a scikit-learn pipeline
- **Data:** 1990 California census, {len(housing):,} districts; target `median_house_value`
- **Test performance:** MAE ${MAE:,}, R² {meta['test_metrics']['r2']} on {meta['test_rows']:,} held-out districts
- **Trained:** {meta['trained_on']} with scikit-learn {meta['sklearn_version']}
- **Limitations:** values are capped at $500,001; prices are from 1990; ISLAND districts are almost absent.
- **Not for:** real property valuation, lending or any decision about real people or homes.
""")
    st.json(meta, expanded=False)

# =============================================================================
# PART B — PRACTICE EXERCISES (solutions are implemented above)
# =============================================================================
# Exercise 1: Cache the model so it loads once.                    → get_model (A2)
# Exercise 2: Retrain automatically if the scikit-learn version
#             changed since the model was saved.                    → version check in get_model
# Exercise 3: Show the typical error next to the prediction.        → m2 metric (A5)
# Exercise 4: Warn when the estimate is near the $500,001 cap.      → st.warning (A5)
# Exercise 5: Plot how the estimate changes with income.            → A6
# Exercise 6: Add batch upload with a template and download.        → A8
#
# =============================================================================
# PART C — QUICK CHECK
# =============================================================================
# Q1. Why @st.cache_resource for the model but @st.cache_data for the DataFrame?
#     Answer: cache_resource keeps one shared object (the model); cache_data caches
#     returned data and gives each caller a safe copy.
# Q2. Why build all 9 columns in build_row?
#     Answer: the pipeline expects exactly the columns it was trained on.
# Q3. Why show the MAE next to the estimate?
#     Answer: users need to know how far off a typical prediction is.
# Q4. Why use st.form?
#     Answer: inputs are collected together and the app predicts once on submit.
# Q5. What must the app tell users about this model?
#     Answer: its data source and age, its typical error and that it isn't for real decisions.
#
# SUMMARY
#   • Load the model once (cache_resource); keep metadata with it.
#   • Map friendly inputs to the model's exact feature columns.
#   • Explain predictions with error, warnings, sensitivity and context.
#   • Offer batch scoring and state the model's limitations.
# © 2026 Upsynz. All rights reserved.
