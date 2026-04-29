# mcp_tools/feature_server.py
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

app = FastAPI(title="Feature Extraction Tool")

class ExtractReq(BaseModel):
    rows: list  # list of log rows (dicts)

FEATURE_COLS = ['duration','src_packets','dst_packets','src_bytes','dst_bytes','protocol_tcp','failed_logins']

@app.post("/extract")
def extract(req: ExtractReq):
    df = pd.DataFrame(req.rows)
    # ensure expected columns exist (fill missing with 0)
    for c in FEATURE_COLS:
        if c not in df.columns:
            df[c] = 0
    X = df[FEATURE_COLS].to_dict(orient='records')
    return {"features": X, "count": len(X)}
