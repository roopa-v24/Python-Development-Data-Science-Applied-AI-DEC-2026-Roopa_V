"""Estimate California district median house values from the command line.

Examples:
    python predict_house_value.py --income 6.5 --ocean "NEAR BAY" --lat 37.85 --lon -122.25
    python predict_house_value.py --batch new_districts.csv
"""
import argparse
import sys
from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).with_name("house_value_model.joblib")


def main():
    p = argparse.ArgumentParser(description="Estimate a district's median house value (1990 California data)")
    p.add_argument("--income", type=float, help="median income in tens of thousands of USD")
    p.add_argument("--age", type=float, default=29, help="median house age in years")
    p.add_argument("--rooms", type=float, default=5.4, help="rooms per household")
    p.add_argument("--households", type=float, default=450)
    p.add_argument("--people", type=float, default=2.9, help="people per household")
    p.add_argument("--lat", type=float, default=35.6)
    p.add_argument("--lon", type=float, default=-119.6)
    p.add_argument("--ocean", default="<1H OCEAN")
    p.add_argument("--batch", help="CSV file to score instead of a single district")
    args = p.parse_args()

    if not MODEL_PATH.exists():
        sys.exit("Model file not found: run the 8.18 classwork notebook first to create house_value_model.joblib")
    model = joblib.load(MODEL_PATH)

    if args.batch:
        df = pd.read_csv(args.batch)
        df["predicted_value"] = model.predict(df).round(-2)
        out = Path(args.batch).with_name(Path(args.batch).stem + "_scored.csv")
        df.to_csv(out, index=False)
        print(f"Scored {len(df)} rows -> {out}")
        return
    if args.income is None:
        p.error("--income is required unless --batch is used")
    rooms = args.rooms * args.households
    row = pd.DataFrame([{"longitude": args.lon, "latitude": args.lat, "housing_median_age": args.age,
                         "total_rooms": rooms, "total_bedrooms": rooms * 0.2,
                         "population": args.people * args.households, "households": args.households,
                         "median_income": args.income, "ocean_proximity": args.ocean}])
    print(f"Estimated median house value: ${model.predict(row)[0]:,.0f}")


if __name__ == "__main__":
    main()
