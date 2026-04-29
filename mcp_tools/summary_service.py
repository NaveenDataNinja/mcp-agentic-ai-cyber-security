from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import requests

COLLECT_URL = "http://127.0.0.1:8001/collect"
ANALYZE_URL = "http://127.0.0.1:8003/analyze"
ALERT_URL = "http://127.0.0.1:8004/alert"
FORENSICS_URL = "http://127.0.0.1:8005/investigate"

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def dashboard():

    def call_api(url):
        try:
            r = requests.post(url, timeout=5)
            return r.json()
        except Exception as e:
            return {"error": str(e)}

    collect = call_api(COLLECT_URL)
    analyze = call_api(ANALYZE_URL)
    alert = call_api(ALERT_URL)
    forensic = call_api(FORENSICS_URL)

    return f"""
    <html>
    <head>
        <title>Cyber AI Security Dashboard</title>
    </head>
    <body>
        <h1>🔐 Cyber Security AI Dashboard</h1>

        <h3>📥 Log Collection</h3>
        <pre>{collect}</pre>

        <h3>🧠 Threat Analysis</h3>
        <pre>{analyze}</pre>

        <h3>🚨 Alert System</h3>
        <pre>{alert}</pre>

        <h3>🕵️ Forensics Reports</h3>
        <pre>{forensic}</pre>

    </body>
    </html>
    """
