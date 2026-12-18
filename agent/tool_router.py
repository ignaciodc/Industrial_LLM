from analytics.kpi_tools import calculate_cycle_stats
from analytics.station_tools import analyze_machine
from analytics.statistical_summary import build_statistical_summary

def execute_tool(plan):
    if not plan or not isinstance(plan, dict):
        return None

    intent = plan.get("intent")
    tool = plan.get("tool")
    machine_id = plan.get("machine_id") or "M1"

    # 1. Direct detection of anomalies
    if intent == "anomaly_detection" or tool == "analyze_machine":
        anomalies = analyze_machine(machine_id)

        # Ensure that the parameters are at the root level for the formatter
        result = anomalies.copy()
        for param in ["mean_temperature", "mean_vibration", "mean_torque"]:
            if param not in result:
                result[param] = None

        # Add KPIs at the root level as a fallback
        kpi = calculate_cycle_stats(machine_id)
        for param in ["mean_cycle_time", "p10", "p50", "std"]:
            result[param] = kpi.get(param)

        return result

    # 2. Cycle analysis with combined summary
    if intent == "cycle_analysis":
        kpi = calculate_cycle_stats(machine_id)
        anomalies = analyze_machine(machine_id)

        # Build combined summary
        summary = build_statistical_summary(kpi, anomalies)

        # Add parameters to the summary so that the formatter can read them.
        for param in ["mean_temperature", "mean_vibration", "mean_torque"]:
            summary[param] = anomalies.get(param, None)

        # Add KPIs at the root level as a fallback
        for param in ["mean_cycle_time", "p10", "p50", "std"]:
            summary[param] = kpi.get(param)

        return summary

    return None