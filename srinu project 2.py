# -----------------------------------
# SMART INCIDENT PRIORITY SYSTEM
# -----------------------------------

from datetime import datetime

# -----------------------------
# INCIDENT SAMPLE DATA
# -----------------------------
incidents = [
    {
        "id": 1,
        "source": "Server Monitoring",
        "title": "CPU usage critical",
        "urgency": 5,          # 1–5
        "impact": 5,           # 1–5
        "reliability": 4,      # 1–5
        "time_reported": "2026-02-18 10:00"
    },
    {
        "id": 2,
        "source": "Customer Support",
        "title": "Login issue reported",
        "urgency": 3,
        "impact": 3,
        "reliability": 3,
        "time_reported": "2026-02-18 10:05"
    },
    {
        "id": 3,
        "source": "Payment Gateway",
        "title": "Transaction failures",
        "urgency": 5,
        "impact": 4,
        "reliability": 5,
        "time_reported": "2026-02-18 10:02"
    },
    {
        "id": 4,
        "source": "Security Tool",
        "title": "Suspicious login attempts",
        "urgency": 4,
        "impact": 5,
        "reliability": 5,
        "time_reported": "2026-02-18 09:58"
    }
]

# -----------------------------
# PRIORITY SCORE FUNCTION
# -----------------------------
def calculate_priority(incident):
    urgency_weight = 0.4
    impact_weight = 0.4
    reliability_weight = 0.2

    score = (
        incident["urgency"] * urgency_weight +
        incident["impact"] * impact_weight +
        incident["reliability"] * reliability_weight
    )

    return round(score * 20, 2)  # convert to 100 scale


# -----------------------------
# ACTION RECOMMENDATION
# -----------------------------
def recommend_action(score):
    if score >= 85:
        return "🚨 Immediate Response"
    elif score >= 70:
        return "⚠ High Priority"
    elif score >= 50:
        return "🔍 Investigate Soon"
    else:
        return "📝 Monitor"


# -----------------------------
# PROCESS INCIDENTS
# -----------------------------
def process_incidents(incident_list):
    results = []

    for inc in incident_list:
        score = calculate_priority(inc)
        action = recommend_action(score)

        results.append({
            "id": inc["id"],
            "source": inc["source"],
            "title": inc["title"],
            "priority_score": score,
            "recommended_action": action,
            "time": inc["time_reported"]
        })

    # Sort by highest priority
    results.sort(key=lambda x: x["priority_score"], reverse=True)
    return results


# -----------------------------
# DISPLAY DASHBOARD
# -----------------------------
def show_dashboard(processed):
    print("\n==============================")
    print("SMART INCIDENT PRIORITY BOARD")
    print("==============================")

    for item in processed:
        print(f"""
ID: {item['id']}
Source: {item['source']}
Issue: {item['title']}
Score: {item['priority_score']}
Action: {item['recommended_action']}
Time: {item['time']}
------------------------------
""")


# -----------------------------
# MAIN
# -----------------------------
processed_incidents = process_incidents(incidents)
show_dashboard(processed_incidents)
