# Planner: decides the investigation workflow and parameters
def plan_task(goal_text=None):
    """
    Returns a simple plan: a list of steps.
    Each step: dict {step, action, params}
    """
    plan = [
        {"step": 1, "action": "fetch_logs", "params": {"limit": 300, "failed_logins_gt": 0}},
        {"step": 2, "action": "extract_features", "params": {}},
        {"step": 3, "action": "detect", "params": {}},
        {"step": 4, "action": "verify", "params": {}},
        {"step": 5, "action": "summarize", "params": {}}
    ]
    return plan

if __name__ == "__main__":
    print("Planner example plan:", plan_task("Investigate suspicious activity"))
