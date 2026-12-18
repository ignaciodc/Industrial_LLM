# ============================================================
# planner.py
#
# Lightweight planner for the industrial multi-stage pipeline.
# It identifies:
#   - the user intent
#   - the target machine (if any)
#   - the analytical tool to execute
#
# Author: ESWA experiments
# ============================================================

import re


def extract_machine_id(question: str):
    """
    Extract the machine identifier (e.g., M1, M2, M15).

    Returns
    -------
    str | None
    """
    match = re.search(r"\bM\d+\b", question.upper())
    return match.group(0) if match else None


INTENT_KEYWORDS = {
    "cycle_analysis": [
        "cycle",
        "cycle time",
        "ct",
        "throughput",
        "production rate",
        "lead time",
        "bottleneck",
        "processing time",
        "processing speed",
        "line speed",
        "takt time",
    ],

    "anomaly_detection": [
        "anomaly",
        "anomalies",
        "abnormal",
        "abnormality",
        "alert",
        "alarm",
        "spc",
        "outlier",
        "unstable",
        "instability",
        "drift",
    ],

    "parameter_analysis": [
        "temperature",
        "vibration",
        "torque",
        "sensor",
        "condition",
        "health",
        "machine status",
    ],
}


def detect_intent(question: str) -> str:
    """
    Detect the user's analytical intent using keyword matching.
    """

    q = question.lower()

    scores = {
        intent: 0
        for intent in INTENT_KEYWORDS
    }

    for intent, keywords in INTENT_KEYWORDS.items():

        for keyword in keywords:

            if keyword in q:
                scores[intent] += 1

    best_intent = max(scores, key=scores.get)

    if scores[best_intent] == 0:
        return "general_analysis"

    return best_intent


def select_tool(machine_id):
    """
    Select the analytical tool.

    Currently the system contains a single analytical tool,
    but this function allows future extensions.
    """

    if machine_id is None:
        return None

    return "analyze_machine"


def plan(question: str):
    """
    Build the execution plan.

    Unlike previous versions, the absence of a machine identifier
    is NOT considered an error because many industrial questions
    are handbook-oriented rather than machine-oriented.
    """

    machine_id = extract_machine_id(question)

    intent = detect_intent(question)

    tool = select_tool(machine_id)

    return {

        "tool": tool,

        "machine_id": machine_id,

        "intent": intent,

    }