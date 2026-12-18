"""Deterministic text report of the analytics result (used by the TOOL baseline)."""
from analytics.specs import SPECS, TREND_THRESHOLD, out_of_range


def _f(value, unit=""):
    return f"{value:.2f}{unit}" if value is not None else "No data"


def format_machine_summary(summary):
    if not summary:
        return "No data available."

    machine = summary.get("machine", "Unknown")

    if summary.get("error") or summary.get("mean_cycle_time") is None and summary.get("mean_temperature") is None:
        return (
            f"Machine Report: {machine}\n"
            f"No data available for this machine.\n"
        )

    perf = summary.get("performance", {})
    mean = perf.get("cycle_time_mean") if perf.get("cycle_time_mean") is not None else summary.get("mean_cycle_time")
    p50 = perf.get("cycle_time_p50") if perf.get("cycle_time_p50") is not None else summary.get("p50")
    std = perf.get("variability") if perf.get("variability") is not None else summary.get("std")

    temperature = summary.get("mean_temperature")
    vibration = summary.get("mean_vibration")
    torque = summary.get("mean_torque")
    trend = summary.get("cycle_trend")

    # Anomalies may be reported at the root (analyze_machine) or under "diagnostics"
    diag = summary.get("diagnostics", {})
    details = diag.get("anomaly_details") or summary.get("anomalies") or []
    n_anomalies = len(details)

    bad = out_of_range({
        "cycle_time": mean,
        "temperature": temperature,
        "vibration": vibration,
        "torque": torque,
    })

    if trend is None:
        trend_txt = "No data"
    elif trend > TREND_THRESHOLD:
        trend_txt = f"increasing ({trend:.2f} s over the window)"
    elif trend < -TREND_THRESHOLD:
        trend_txt = f"decreasing ({abs(trend):.2f} s over the window)"
    else:
        trend_txt = f"stable ({trend:.2f} s over the window)"

    msg = (
        f"Machine Report: {machine}\n"
        f"----------------------------------\n"
        f"Mean cycle time: {_f(mean, ' s')}\n"
        f"Cycle time P50: {_f(p50, ' s')}\n"
        f"Cycle time std: {_f(std, ' s')}\n"
        f"Cycle trend: {trend_txt}\n"
        f"Mean temperature: {_f(temperature, ' °C')}\n"
        f"Mean vibration: {_f(vibration)}\n"
        f"Mean torque: {_f(torque)}\n"
        f"Last-sample anomalies: {n_anomalies}\n"
        f"Parameters outside nominal range: {', '.join(bad) if bad else 'none'}\n"
    )
    if n_anomalies:
        msg += f"Anomaly details: {details}\n"
    msg += "Status: " + (
        "check machine for abnormal behavior.\n" if (bad or n_anomalies or abs(trend or 0) > TREND_THRESHOLD)
        else "machine operating normally.\n"
    )
    msg += "----------------------------------\n"
    return msg
