# agents/analyzer_agent.py
from typing import List
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
import numpy as np
import logging

LOG = logging.getLogger("analyzer")

app = FastAPI(title="Analyzer Agent")


class LogRecord(BaseModel):
    timestamp: str
    username: str
    ip: str
    failed_logins: int


class AnalysisResult(BaseModel):
    risk: str
    reason: str
    score: float
    suspicious_records: List[LogRecord] = []


def analyze_core(records: List[LogRecord]) -> AnalysisResult:
    """
    Core logic used by both:
    - FastAPI endpoint
    - Orchestrator (direct function call)
    """
    if not records:
        LOG.info("Empty payload to analyze")
        return AnalysisResult(
            risk="LOW",
            reason="No data",
            score=0.0,
            suspicious_records=[]
        )

    failed = [r.failed_logins for r in records]
    avg_failed = float(np.mean(failed)) if failed else 0.0

    # Rule: >= 3 failed attempts is suspicious
    suspicious = [r for r in records if r.failed_logins >= 3]

    if suspicious:
        risk = "HIGH"
        reason = f"{len(suspicious)} records matched failed_login threshold"
    else:
        risk = "LOW"
        reason = "No suspicious spikes"

    return AnalysisResult(
        risk=risk,
        reason=reason,
        score=avg_failed,
        suspicious_records=suspicious
    )


@app.post(
    "/analyze",
    response_model=AnalysisResult,
    summary="Analyze a list of logs",
    tags=["analyzer"],
)
def analyze(records: List[LogRecord]):
    """
    HTTP API wrapper (optional, for demo). Orchestrator uses analyze_core().
    """
    try:
        result = analyze_core(records)
        LOG.info("Analyzed %d records -> risk=%s", len(records), result.risk)
        return result
    except Exception as e:
        LOG.exception("Analyzer error")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    # Local test (collector must be running log_server)
    from collector_agent import fetch_logs

    rows_raw = fetch_logs(limit=5, failed_logins_gt=0)
    rows = [LogRecord(**r) for r in rows_raw]
    summary = analyze_core(rows)
    print("Analysis result:", summary)
