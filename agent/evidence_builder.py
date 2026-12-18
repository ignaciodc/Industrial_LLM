# evidence_builder.py
from analytics.specs import out_of_range

def build_evidence(tool_result):
    """
Build a consistent evidence dictionary for the LLM.
Use the plain output of `analyze_machine(...)` as the primary format,
but still tolerate structures with 'performance' and 'diagnostics'.
    """

    if tool_result is None:
        return {}



    # Compatibility: If sub-blocks exist, use them; otherwise, use tool_result directly
    performance = tool_result.get("performance") or tool_result
    diagnostics = tool_result.get("diagnostics") or tool_result

    source_perf = performance if isinstance(performance, dict) else tool_result
    source_diag = diagnostics if isinstance(diagnostics, dict) else tool_result

    def rnd(value, decimals=2):
        try:
            return round(float(value), decimals)
        except (ValueError, TypeError):
            return value

    evidence = {
    "machine": tool_result.get("machine"),
    "cycle_time_mean": rnd(performance.get("mean_cycle_time")),
    "cycle_time_std": rnd(performance.get("std_cycle_time")),
    "cycle_trend": rnd(performance.get("cycle_trend")),
    "mean_temperature": rnd(performance.get("mean_temperature")),
    "temperature_z": performance.get("temperature_z", 0),
    "mean_vibration": rnd(performance.get("mean_vibration")),
    "vibration_z": performance.get("vibration_z", 0),
    "mean_torque": rnd(performance.get("mean_torque")),
    "torque_z": performance.get("torque_z", 0),
    "anomaly": diagnostics.get("anomaly_detected", False),
    "anomaly_details": diagnostics.get("anomalies", []),
    "error": tool_result.get("error")
}

    # Parameters whose mean lies outside the nominal range (config/nominal_ranges.json)
    evidence["out_of_range"] = out_of_range({
        "cycle_time": performance.get("mean_cycle_time"),
        "temperature": performance.get("mean_temperature"),
        "vibration": performance.get("mean_vibration"),
        "torque": performance.get("mean_torque"),
    })

    return evidence