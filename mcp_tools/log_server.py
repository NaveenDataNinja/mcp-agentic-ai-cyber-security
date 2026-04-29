# mcp_tools/log_server.py
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import os  
from typing import Optional


app = FastAPI(title="Log Reader Tool")

class FetchReq(BaseModel):
    limit: int = 200
    failed_logins_gt: Optional[int] = None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "sample_synthetic.csv")

@app.post("/fetch")
def fetch(req: FetchReq):
    # read CSV (small, local for demo)
    df = pd.read_csv(DATA_PATH)
    if req.failed_logins_gt is not None:
        df = df[df["failed_logins"] > req.failed_logins_gt]
    records = df.head(req.limit).to_dict(orient="records")
    return {"count": len(records), "records": records}
