# agents/forensics_server.py
from typing import Dict
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from reportlab.pdfgen import canvas
from datetime import datetime
import os
import logging

LOG = logging.getLogger("forensics")

app = FastAPI(title="Forensics Agent")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR = os.path.join(BASE_DIR, "..", "forensics_reports")
os.makedirs(REPORT_DIR, exist_ok=True)


class Incident(BaseModel):
    ip: str
    username: str
    summary: str
    details: Dict[str, str]


class ForensicsResult(BaseModel):
    report_path: str


def investigate_core(incident: Incident) -> ForensicsResult:
    """
    Generate a PDF report for the incident.
    """
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(REPORT_DIR, f"incident_report_{ts}.pdf")

    c = canvas.Canvas(path)
    c.setTitle("Cyber Attack Forensics Report")

    c.drawString(50, 800, "Cyber Attack Forensics Report")
    c.drawString(50, 780, f"Generated at: {datetime.now().isoformat()}")

    y = 750
    c.drawString(50, y, f"IP: {incident.ip}")
    y -= 20
    c.drawString(50, y, f"Username: {incident.username}")
    y -= 20
    c.drawString(50, y, f"Summary: {incident.summary}")
    y -= 30
    c.drawString(50, y, "Details:")
    y -= 20

    for k, v in incident.details.items():
        text = f"{k}: {v}"
        c.drawString(60, y, text if len(text) < 100 else text[:100] + "...")
        y -= 18
        if y < 100:
            c.showPage()
            y = 800

    c.save()

    LOG.info("Forensics PDF created: %s", path)
    return ForensicsResult(report_path=path)


@app.post("/investigate", response_model=ForensicsResult, tags=["forensics"])
def investigate(incident: Incident):
    """
    HTTP API wrapper. Orchestrator uses investigate_core().
    """
    try:
        return investigate_core(incident)
    except Exception as e:
        LOG.exception("Forensics error")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    sample = Incident(
        ip="192.168.1.10",
        username="admin",
        summary="Multiple failed login attempts from this IP",
        details={"note": "Sample test run"},
    )
    print(investigate_core(sample))
