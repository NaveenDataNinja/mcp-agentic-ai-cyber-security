from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Optional
import requests

FETCH_URL = "http://127.0.0.1:8002/fetch"

app = FastAPI(title="Collector Agent Server")

class CollectReq(BaseModel):
    limit: int = 200
    failed_logins_gt: Optional[int] = None


def fetch_logs(limit=200, failed_logins_gt=None):
    payload = {"limit": limit, "failed_logins_gt": failed_logins_gt}
    r = requests.post(FETCH_URL, json=payload, timeout=10)
    return r.json().get("records", [])


@app.post("/collect")
def collect(req: CollectReq):
    rows = fetch_logs(req.limit, req.failed_logins_gt)
    return {"records": rows}
