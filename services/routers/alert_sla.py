
from fastapi import Query


@router.get("/filter")
def filter_sla_alerts(
    status: str = Query(
        ...,
        description="WITHIN_SLA, AT_RISK, BREACHED, COMPLETED"
    )
):
    allowed_statuses = {
        "WITHIN_SLA",
        "AT_RISK",
        "BREACHED",
        "COMPLETED"
    }

    status = status.upper()

    if status not in allowed_statuses:
        return {
            "message": "Invalid SLA status",
            "allowed_statuses": sorted(allowed_statuses)
        }

    filtered_alerts = []

    for alert in report_alerts:
        sla_data = calculate_alert_sla(alert)

        if sla_data["sla_status"] == status:
            filtered_alerts.append(sla_data)

    return {
        "filter_status": status,
        "total_records": len(filtered_alerts),
        "alerts": filtered_alerts
    }
