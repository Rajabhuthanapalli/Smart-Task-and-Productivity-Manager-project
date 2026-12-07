
from datetime import datetime

SLA_HOURS = 24


def calculate_alert_sla(alert):
    created_at = datetime.fromisoformat(
        alert["created_at"]
    )

    current_time = datetime.utcnow()
    elapsed_hours = (
        current_time - created_at
    ).total_seconds() / 3600

    remaining_hours = max(
        SLA_HOURS - elapsed_hours, 0
    )

    if alert.get("status") == "RESOLVED":
        sla_status = "COMPLETED"
    elif elapsed_hours >= SLA_HOURS:
        sla_status = "BREACHED"
    elif elapsed_hours >= SLA_HOURS * 0.75:
        sla_status = "AT_RISK"
    else:
        sla_status = "WITHIN_SLA"

    return {
        "alert_id": alert.get("id"),
        "elapsed_hours": round(elapsed_hours, 2),
        "remaining_hours": round(remaining_hours, 2),
        "sla_status": sla_status
    }
