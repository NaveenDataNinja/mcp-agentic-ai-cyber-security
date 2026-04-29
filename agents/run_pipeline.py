# Simple orchestrator that uses planner -> collector -> analyzer -> alert -> forensics -> summary
from planner_agent import plan_task
from collector_agent import fetch_logs
from analyzer_agent import analyze
from alert_agent import check_and_alert
from MCP_Agentic_CyberAI.agents.forensics_server import build_evidence
import requests, json, os, time

SUMMARY_URL = "http://127.0.0.1:8004/summarize"
OUTPUT_DIR = "../output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def run_demo(limit=200):
    print("=== Pipeline start ===")
    plan = plan_task()
    print("Plan:", plan)
    # Step 1: collect
    rows = fetch_logs(limit=limit, failed_logins_gt=0)
    print("Collected rows:", len(rows))
    if not rows:
        print("No logs to analyze. Exiting.")
        return
    # Step 2: analyze
    results = analyze(rows)
    print("Analyzed items:", len(results))
    # Step 3: alerts
    alerts = check_and_alert(results)
    print("Alerts generated:", len(alerts))
    # Step 4: forensics
    evidence = build_evidence(results)
    print("Evidence items:", len(evidence))
    # Step 5: summary via MCP Summary Service
    try:
        r = requests.post(SUMMARY_URL, json={"incidents": results}, timeout=10)
        summary_text = r.json().get("text", "")
    except Exception as e:
        summary_text = f"Summary service error: {e}"
    # Save outputs
    ts = time.strftime("%Y%m%d_%H%M%S")
    with open(os.path.join(OUTPUT_DIR, f"audit_log_{ts}.json"), "w") as f:
        json.dump({"results_count": len(results), "alerts": alerts, "evidence_count": len(evidence), "summary": summary_text}, f, indent=2)
    print("Pipeline finished. Summary:", summary_text)
    print("Outputs saved to", OUTPUT_DIR)

if __name__ == "__main__":
    run_demo(limit=200)
