import time
import requests

COLLECT_URL = "http://127.0.0.1:8001/collect"
ANALYZE_URL = "http://127.0.0.1:8003/analyze"
ALERT_URL = "http://127.0.0.1:8004/alert"
FORENSICS_URL = "http://127.0.0.1:8005/investigate"

print("\n🚀 Agentic AI Cyber Pipeline Started...\n")

while True:

    # -------- COLLECT --------
    print("\n📥 Step 1: Collecting network logs...")
    records = []
    try:
        r = requests.post(COLLECT_URL, json={"limit": 200})
        records = r.json().get("records", [])
        print("✔️ Logs collected:", len(records))
    except Exception as e:
        print("❌ Collect error:", e)

    # -------- ANALYZE --------
    print("\n🧠 Step 2: Running threat analysis...")
    analysis = {}
    try:
        r = requests.post(ANALYZE_URL, json=records)
        analysis = r.json()
        print("✔️ Risk:", analysis.get("risk"))
    except Exception as e:
        print("❌ Analyze error:", e)

    # -------- ALERT --------
    print("\n🚨 Step 3: Risk alert check...")
    alert = {}
    try:
        r = requests.post(ALERT_URL, json=analysis)
        alert = r.json()
        print("✔️ Alert Fired?:", alert.get("fired"))
    except Exception as e:
        print("❌ Alert error:", e)

    # -------- FORENSICS ONLY IF ALERT FIRED --------
    print("\n🕵️ Step 4: Deep forensics investigation...")
    try:
        if alert.get("fired"):
            incident = {
                "ip": analysis["suspicious_records"][0]["ip"],
                "username": analysis["suspicious_records"][0]["username"],
                "summary": analysis["reason"],
                "details": {"note": "Automatic pipeline trigger"}
            }

            r = requests.post(FORENSICS_URL, json=incident)
            print("✔️ Forensics Report:", r.json())
        else:
            print("ℹ️ No forensic report (no alert)")
    except Exception as e:
        print("❌ Forensics error:", e)

    print("\n✨ Cycle complete — waiting 10 seconds...\n")
    time.sleep(10)
