"""
Upsynz Batch API — a small FastAPI service used in Unit 11.10 (sample data, for teaching).
Run:  python batch_api.py      → http://127.0.0.1:8001/docs
Write endpoints need the header  X-API-Key: <value of UPSYNZ_API_KEY, default "demo-key">
"""
import os
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

HERE = Path(__file__).resolve().parent
BATCHES = pd.read_csv(HERE / "knowledge_base" / "Batches_and_Fees.csv")
BOOKED = {"B-2611-CHN-WD": 30, "B-2611-ONL-WD": 41, "B-2612-CHN-WE": 19, "B-2612-ONL-WE": 52,
          "B-2701-CHN-WD": 8, "B-2701-ONL-WE": 15}
API_KEY = os.environ.get("UPSYNZ_API_KEY", "demo-key")
ENQUIRIES = []

app = FastAPI(title="Upsynz Batch API", version="1.0")


def as_dict(r):
    return {"batch_id": r["batch_id"], "mode": r["mode"], "location": r["location"], "start_date": r["start_date"],
            "timing": r["timing"], "fee_inr": int(r["fee_inr"]), "seats_left": int(r["seats"]) - BOOKED.get(r["batch_id"], 0)}


@app.get("/batches")
def list_batches(mode: str | None = None):
    df = BATCHES if mode is None else BATCHES[BATCHES["mode"] == mode]
    return [as_dict(r) for _, r in df.iterrows()]


@app.get("/batches/{batch_id}")
def get_batch(batch_id: str):
    row = BATCHES[BATCHES["batch_id"] == batch_id.upper()]
    if row.empty:
        raise HTTPException(404, f"Unknown batch {batch_id}")
    return as_dict(row.iloc[0])


class Enquiry(BaseModel):
    batch_id: str
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$")
    message: str = Field(max_length=500)


@app.post("/enquiries", status_code=201)
def create_enquiry(e: Enquiry, x_api_key: str = Header(default="")):
    if x_api_key != API_KEY:
        raise HTTPException(401, "Invalid or missing API key")
    get_batch(e.batch_id)
    ENQUIRIES.append(e.model_dump())
    return {"enquiry_id": f"ENQ-{len(ENQUIRIES):04d}", **e.model_dump()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
