def build_statistical_summary(kpi_data, anomaly_data):
    """
   Build a combined statistical summary of KPIs and anomalies.
    """

    return {
        "type": "industrial_summary",
        "machine": kpi_data.get("machine") if kpi_data else "Unknown",
        "performance": {
            "cycle_time_mean": kpi_data.get("mean_cycle_time") if kpi_data else None,
            "cycle_time_p50": kpi_data.get("p50") if kpi_data else None,
            "variability": kpi_data.get("std") if kpi_data else None
        },
        "diagnostics": {
            "anomalies_detected": len(anomaly_data.get("anomalies", [])) if anomaly_data else 0,
            "anomaly_details": anomaly_data.get("anomalies", []) if anomaly_data else []
        }
    }