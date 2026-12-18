def format_machine_summary(summary):
    if not summary:
        return "No data available."

    machine = summary.get("machine", "Unknown")

    # Cycle KPIs (fallback to the root level)
    perf = summary.get("performance", {})
    mean = perf.get("cycle_time_mean") if perf.get("cycle_time_mean") is not None else summary.get("mean_cycle_time")
    p50 = perf.get("cycle_time_p50") if perf.get("cycle_time_p50") is not None else summary.get("p50")
    std = perf.get("variability") if perf.get("variability") is not None else summary.get("std")

    mean_str = f"{mean:.2f} s" if mean is not None else "No data"
    p50_str = f"{p50:.2f} s" if p50 is not None else "No data"
    std_str = f"{std:.2f} s" if std is not None else "No data"

    # Machine parameters
    temperature = summary.get("mean_temperature")
    vibration = summary.get("mean_vibration")
    torque = summary.get("mean_torque")

    temperature_str = f"{temperature:.2f} °C" if temperature is not None else "No data"
    vibration_str = f"{vibration:.2f}" if vibration is not None else "No data"
    torque_str = f"{torque:.2f}" if torque is not None else "No data"

    # Anomalies
    diag = summary.get("diagnostics", {})
    anomalies = diag.get("anomalies_detected", 0)
    details = diag.get("anomaly_details", [])

    # Build formatted message
    msg = (
        f"Machine Report: {machine}\n"
        f"----------------------------------\n"
        f"Cycle Time Mean (mean_cycle_time): {mean_str}\n"
        f"Cycle Time P50 (50th percentile): {p50_str}\n"
        f"Variability (Std): {std_str}\n\n"
        f"Temperature: {temperature_str}\n"
        f"Vibration: {vibration_str}\n"
        f"Torque: {torque_str}\n\n"
        f"Anomalies Detected: {anomalies}\n"
    )

    if anomalies > 0:
        msg += f"Anomaly Details: {details}\n"
        msg += "Status: Check machine for abnormal behavior.\n"
    else:
        msg += "Status: Machine operating normally.\n"

    msg += "----------------------------------\n"
    return msg