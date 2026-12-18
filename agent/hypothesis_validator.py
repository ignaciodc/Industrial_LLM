"""
Lightweight hypothesis validator.

Checks the hypothesis implied by the question (increasing trend, stability,
anomaly, parameter out of its nominal range) against the structured evidence.
The outcome is an annotation passed to the prompt; it does not filter evidence.
"""
from analytics.specs import SPECS, TREND_THRESHOLD

_PARAMETER_WORDS = {
    "temperature": ("temperature", "overheating", "hot"),
    "vibration": ("vibration",),
    "torque": ("torque",),
}


def _num(value):
    try:
        return float(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def validate_hypothesis(question, evidence):
    result = {"hypothesis_detected": None, "supported": False, "reason": ""}

    if not question or not evidence:
        result["reason"] = "Missing question or evidence"
        return result

    if evidence.get("error"):
        result["reason"] = f"No evidence available: {evidence['error']}"
        return result

    q = question.lower()
    trend = _num(evidence.get("cycle_trend"))
    anomaly = evidence.get("anomaly", False)
    anomaly_details = evidence.get("anomaly_details", [])
    out = evidence.get("out_of_range", [])

    # Increasing cycle-time trend
    if "increasing" in q or "increase" in q:
        result["hypothesis_detected"] = "increase"
        if trend is not None and trend > TREND_THRESHOLD:
            result["supported"] = True
            result["reason"] = f"Positive cycle trend detected ({trend:.2f} s over the observation window)"
        else:
            result["reason"] = "No significant increasing trend detected"

    # Stability
    elif "stable" in q or "stability" in q:
        result["hypothesis_detected"] = "stability"
        unstable = anomaly or bool(out) or (trend is not None and abs(trend) > TREND_THRESHOLD)
        if unstable:
            result["reason"] = (
                f"Not stable: anomalies={anomaly_details}, parameters out of range={out}, trend={trend}"
            )
        else:
            result["supported"] = True
            result["reason"] = "No anomalies, trend or out-of-range parameters detected"

    # Anomaly on the last sample
    elif "anomaly" in q or "anomalies" in q:
        result["hypothesis_detected"] = "anomaly"
        if anomaly:
            result["supported"] = True
            result["reason"] = f"Anomalies detected: {anomaly_details}"
        else:
            result["reason"] = "No anomalies detected"

    # Parameter above / below its nominal range
    else:
        for parameter, words in _PARAMETER_WORDS.items():
            if any(w in q for w in words) and any(
                k in q for k in ("high", "low", "abnormal", "overheating", "hot", "range", "nominal")
            ):
                spec = SPECS[parameter]
                value = _num(evidence.get(f"mean_{parameter}"))
                result["hypothesis_detected"] = f"{parameter}_out_of_range"
                if value is None:
                    result["reason"] = f"No {parameter} data"
                elif parameter in out:
                    result["supported"] = True
                    result["reason"] = (
                        f"Mean {parameter} {value:.2f} is outside the nominal range "
                        f"[{spec['min']}, {spec['max']}]"
                    )
                else:
                    result["reason"] = (
                        f"Mean {parameter} {value:.2f} is within the nominal range "
                        f"[{spec['min']}, {spec['max']}]"
                    )
                return result
        result["reason"] = "No explicit hypothesis detected in the question"

    return result
