# agents/alert_server.py
from typing import List
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
import json
import os
import datetime
import logging

LOG = logging.getLogger("alert")

app = FastAPI(title="Alert Agent")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ALERT_DIR = os.path.join(BASE_DIR, "..", "logs")
os.makedirs(ALERT_DIR, exist_ok=True)


class AnalysisIn(BaseModel):
    risk: str
    reason: str
    score: float
    suspicious_records: List[dict] = []


class AlertResult(BaseModel):
    fired: bool
    alerts: List[dict]


def alert_core(analysis: AnalysisIn) -> AlertResult:
    """
    Decide whether to fire an alert and store audit JSON.
    """
    alerts: List[dict] = []
    fired = False

    try:
        if analysis.risk == "HIGH" or analysis.score >= 2.0:
            fired = True
            alert = {
                "timestamp": datetime.datetime.utcnow().isoformat(),
                "risk": analysis.risk,
                "reason": analysis.reason,
                "score": analysis.score,
                "suspicious_count": len(analysis.suspicious_records),
            }
            alerts.append(alert)

            fname = os.path.join(
                ALERT_DIR,
                f"alert_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            )
            with open(fname, "w") as f:
                json.dump(alert, f, indent=2)

            LOG.info("ALERT FIRED: %s", alert)
        else:
            LOG.info("No alert fired. risk=%s score=%.2f", analysis.risk, analysis.score)

        return AlertResult(fired=fired, alerts=alerts)
    except Exception as e:
        LOG.exception("Alert error")
        # when called directly, just raise; orchestrator will catch
        raise


@app.post("/alert", response_model=AlertResult, tags=["alert"])
def alert(analysis: AnalysisIn):
    """
    HTTP API wrapper. Orchestrator uses alert_core().
    """
    try:
        return alert_core(analysis)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    sample = AnalysisIn(
        risk="HIGH",
        reason="Test high risk",
        score=5.0,
        suspicious_records=[],
    )
    print(alert_core(sample))
