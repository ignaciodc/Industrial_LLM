
def validate_hypothesis(question, evidence):
    """
Decide whether the hypothesis implied in the question is supported by the data.
Use actual numerical values ​​from the evidence.
    """

    result = {
        "hypothesis_detected": None,
        "supported": False,
        "reason": ""
    }

    if not question or not evidence:
        result["reason"] = "Missing question or evidence"
        return result

    q = question.lower()
    trend = evidence.get("cycle_trend")
    anomaly = evidence.get("anomaly", False)
    anomaly_details = evidence.get("anomaly_details", [])

    # Normalize trend to float if possible
    try:
        trend_value = float(trend) if trend is not None else None
    except (TypeError, ValueError):
        trend_value = None

    # Hipótesis: tendencia creciente
    if "increasing" in q or "increase" in q:
        result["hypothesis_detected"] = "increase"

        if trend_value is not None and trend_value > 0.1:
            result["supported"] = True
            result["reason"] = f"Positive cycle trend detected ({trend_value:.2f} s/cycle)"
        else:
            result["supported"] = False
            result["reason"] = "No significant increasing trend detected"

    # Hipótesis: estabilidad
    elif "stable" in q or "stability" in q:
        result["hypothesis_detected"] = "stability"

        if anomaly:
            result["supported"] = False
            result["reason"] = f"Anomalies detected: {anomaly_details}"
        else:
            result["supported"] = True
            result["reason"] = "No anomalies detected"

    # Hipótesis: anomalías
    elif "anomaly" in q or "anomalies" in q:
        result["hypothesis_detected"] = "anomaly"

        if anomaly:
            result["supported"] = True
            result["reason"] = f"Anomalies detected: {anomaly_details}"
        else:
            result["supported"] = False
            result["reason"] = "No anomalies detected"

    # Hipótesis: temperatura alta
    elif "temperature" in q and ("high" in q or "overheating" in q or "hot" in q):
        result["hypothesis_detected"] = "high_temperature"

        temp = evidence.get("mean_temperature")
        try:
            temp_value = float(temp) if temp is not None else None
        except (TypeError, ValueError):
            temp_value = None

        if temp_value is not None and temp_value > 80:
            result["supported"] = True
            result["reason"] = f"High temperature detected ({temp_value:.2f} °C)"
        else:
            result["supported"] = False
            result["reason"] = "Temperature is not abnormally high"

    else:
        result["reason"] = "No explicit hypothesis detected in the question"

    return result