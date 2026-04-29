from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import requests
import json
import socket

app = FastAPI()

COLLECT = "http://127.0.0.1:8001/collect"
ANALYZE = "http://127.0.0.1:8003/analyze"
ALERT = "http://127.0.0.1:8004/alert"

def check_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        s.connect(("127.0.0.1", port))
        s.close()
        return True
    except:
        return False

@app.get("/", response_class=HTMLResponse)
def home():

    try:
        logs = requests.post(COLLECT, json={"limit": 20}, timeout=3).json()
    except:
        logs = {"records": []}

    try:
        analysis = requests.post(ANALYZE, json=logs.get("records", []), timeout=3).json()
    except:
        analysis = {"risk": "LOW", "score": 0, "suspicious_records": []}

    try:
        alert = requests.post(ALERT, json=analysis, timeout=3).json()
    except:
        alert = {"alerts": []}

    logs_str = json.dumps(logs, indent=2)
    analysis_str = json.dumps(analysis, indent=2)
    alert_str = json.dumps(alert, indent=2)

    port_status = {
        8001: check_port(8001),
        8003: check_port(8003),
        8004: check_port(8004),
        8005: check_port(8005),
    }

    total_logs = len(logs.get("records", []))
    risk_level = analysis.get("risk", "LOW")
    alert_count = len(alert.get("alerts", []))
    risk_score = analysis.get("score", 0)
    suspicious_count = len(analysis.get("suspicious_records", []))
    risk_class = risk_level.lower()

    html = f"""
<!DOCTYPE html>
<html>
<head>
<title>Cyber AI Live Command Center</title>
<meta http-equiv="refresh" content="12">

<style>
body {{
    margin:0;
    font-family: 'Segoe UI', sans-serif;
    background:#040d1a;
    color:#e0f7ff;
    overflow-x:hidden;
}}

body::before {{
    content:"";
    position:fixed;
    width:200%;
    height:200%;
    background-image:
      linear-gradient(rgba(0,255,255,0.05) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0,255,255,0.05) 1px, transparent 1px);
    background-size:70px 70px;
    animation:moveGrid 30s linear infinite;
    z-index:-2;
}}

@keyframes moveGrid {{
    from {{transform:translate(0,0);}}
    to {{transform:translate(-70px,-70px);}}
}}

body::after {{
    content:"";
    position:fixed;
    width:100%;
    height:100%;
    background:repeating-linear-gradient(
        to bottom,
        transparent,
        transparent 2px,
        rgba(0,255,255,0.02) 3px
    );
    pointer-events:none;
    z-index:-1;
}}

.sidebar {{
    width:230px;
    height:100vh;
    position:fixed;
    background:rgba(0,20,40,0.75);
    backdrop-filter:blur(10px);
    padding:30px 20px;
    border-right:1px solid rgba(0,255,255,0.2);
}}

.sidebar h2 {{
    color:#00f7ff;
}}

.nav-item {{
    margin:20px 0;
    cursor:pointer;
    transition:0.3s;
}}

.nav-item:hover {{
    color:#00f7ff;
    transform:translateX(6px);
}}

.main {{
    margin-left:250px;
    padding:40px;
}}

.topbar {{
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:20px;
}}

.ai-status {{
    color:#00ffcc;
    animation:blinkAI 2s infinite;
}}

@keyframes blinkAI {{
    0% {{opacity:1;}}
    50% {{opacity:0.4;}}
    100% {{opacity:1;}}
}}

.kpis {{
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:25px;
    margin-bottom:30px;
}}

.kpi {{
    background:rgba(0,30,60,0.6);
    padding:20px;
    border-radius:14px;
    border:1px solid rgba(0,255,255,0.3);
    transition:0.4s;
}}

.kpi:hover {{
    transform:translateY(-8px);
    box-shadow:0 0 25px rgba(0,255,255,0.5);
}}

.grid {{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(450px,1fr));
    gap:25px;
}}

.card {{
    background:rgba(0,30,60,0.6);
    padding:25px;
    border-radius:16px;
    border:1px solid rgba(0,255,255,0.3);
    transition:0.4s;
    animation:floatCard 5s ease-in-out infinite;
}}

.card:hover {{
    transform:translateY(-8px);
    box-shadow:0 0 35px rgba(0,255,255,0.6);
}}

@keyframes floatCard {{
    0% {{transform:translateY(0);}}
    50% {{transform:translateY(-6px);}}
    100% {{transform:translateY(0);}}
}}

pre {{
    background:#000814;
    padding:15px;
    border-radius:10px;
    max-height:250px;
    overflow-x:auto;
    font-size:13px;
}}

.high {{
    color:#ff0044;
    animation:pulseRisk 1.5s infinite;
}}

@keyframes pulseRisk {{
    0% {{text-shadow:0 0 5px red;}}
    50% {{text-shadow:0 0 20px red;}}
    100% {{text-shadow:0 0 5px red;}}
}}

.running {{color:#00ff99;}}
.error {{color:#ff4d4d;}}

</style>

<script>
function updateClock() {{
    const now = new Date();
    document.getElementById("clock").innerHTML =
        now.toLocaleTimeString();
}}
setInterval(updateClock,1000);

window.onload=function(){{
    updateClock();
}};
</script>

</head>

<body>

<div class="sidebar">
    <h2>Cyber AI</h2>
    <div class="nav-item">Dashboard</div>
    <div class="nav-item">Threat Analysis</div>
    <div class="nav-item">Alerts</div>
    <div class="nav-item">System Health</div>
</div>

<div class="main">

<div class="topbar">
    <div>
        <h1>🚀 AI Cyber Command Center</h1>
        <div class="ai-status">● AI Engine Active</div>
    </div>
    <div id="clock"></div>
</div>

<div class="kpis">
    <div class="kpi">
        <h3>Total Logs</h3>
        <p>{total_logs}</p>
    </div>
    <div class="kpi">
        <h3>Risk Level</h3>
        <p class="{risk_class}">{risk_level}</p>
    </div>
    <div class="kpi">
        <h3>Alerts</h3>
        <p>{alert_count}</p>
    </div>
</div>

<div class="grid">

<div class="card">
<h3>⚖ Threat Evaluation Engine</h3>
<ul>
<li>Failed Logins ≥ 5 → Suspicious</li>
<li>Suspicious Records ≥ 2 → Escalation</li>
<li>Risk Score ≥ 3.0 → HIGH Risk</li>
</ul>
<p><strong>Risk Score:</strong> {risk_score}</p>
<p><strong>Suspicious Records:</strong> {suspicious_count}</p>
<p><strong>Final Classification:</strong> <span class="{risk_class}">{risk_level}</span></p>
</div>

<div class="card">
<h3>📥 Logs</h3>
<pre>{logs_str}</pre>
</div>

<div class="card">
<h3>🧠 Threat Analysis</h3>
<pre>{analysis_str}</pre>
</div>

<div class="card">
<h3>🚨 Alerts</h3>
<pre>{alert_str}</pre>
</div>

<div class="card">
<h3>🖥 System Health</h3>
<p>Collector: <span class="{'running' if port_status[8001] else 'error'}">{'Running' if port_status[8001] else 'Down'}</span></p>
<p>Analyzer: <span class="{'running' if port_status[8003] else 'error'}">{'Running' if port_status[8003] else 'Down'}</span></p>
<p>Alert Engine: <span class="{'running' if port_status[8004] else 'error'}">{'Running' if port_status[8004] else 'Down'}</span></p>
<p>Forensics: <span class="{'running' if port_status[8005] else 'error'}">{'Running' if port_status[8005] else 'Down'}</span></p>
</div>

</div>
</div>

</body>
</html>
"""
    return html