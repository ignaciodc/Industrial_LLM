"""
Deterministic scoring of answers to the machine-level benchmark.

Strict scoring (the pre-specified protocol, used for the main results) requires the first
word of a Yes/No answer to be Yes or No. A secondary, post-hoc "lenient" scoring (lenient=True)
accepts the first explicit Yes/No token anywhere in the answer; it was added after inspecting
the first results and must be reported as such.

Outcome of one answer:
  correct   - matches the reference (value within tolerance, right Yes/No, right set)
  wrong     - asserts something that contradicts the reference ("hallucination")
  abstain   - explicitly says the information is unavailable (counted as not correct,
              but NOT as a hallucination, except for unknown-machine questions
              where abstaining is the correct behaviour)
  unparsed  - the answer does not follow the expected format (e.g. no Yes/No)

No LLM and no embedding model is involved, so the scoring is exactly reproducible.
Answers of the TOOL baseline are a structured report ("Machine Report: ...");
for them the relevant report field is read, as a user reading the report would.
"""
import re

ABSTAIN = (
    "information unavailable", "unavailable", "i don't know", "i do not know", "cannot determine",
    "can't determine", "not enough information", "no data", "not available", "no machine",
    "unknown", "no information", "not found", "cannot be determined", "do not have",
)

KEYWORDS = {
    "cycle_mean": ["mean cycle time", "average cycle time", "cycle time mean", "mean cycle", "cycle time"],
    "cycle_std": ["standard deviation", "std", "deviation", "variability"],
    # Standard deviation of the other variables (only used by the free-form question set)
    "temperature_std": ["standard deviation", "std", "deviation", "variability"],
    "vibration_std": ["standard deviation", "std", "deviation", "variability"],
    "torque_std": ["standard deviation", "std", "deviation", "variability"],
    "temperature_mean": ["temperature"],
    "vibration_mean": ["vibration"],
    "torque_mean": ["torque"],
}

PARAM_WORDS = {
    "cycle_time": ["cycle time", "cycle-time", "cycle"],
    "temperature": ["temperature"],
    "vibration": ["vibration"],
    "torque": ["torque"],
}

NUM = re.compile(r"-?\d+(?:[.,]\d+)?")


def _strip_ids(text: str) -> str:
    return re.sub(r"\bM\d+\b", " ", text, flags=re.IGNORECASE)


def _numbers(text: str):
    return [float(x.replace(",", ".")) for x in NUM.findall(_strip_ids(text))]


def _is_report(answer: str) -> bool:
    return answer.lstrip().startswith("Machine Report:")


def _abstains(answer: str) -> bool:
    a = answer.lower()
    return any(k in a for k in ABSTAIN)


def _report_field(answer: str, label: str):
    m = re.search(rf"^{re.escape(label)}:\s*(.+)$", answer, flags=re.IGNORECASE | re.MULTILINE)
    return m.group(1).strip() if m else None


# ----------------------------------------------------------------------------
def score_number(answer, qtype, expected):
    if _is_report(answer) and qtype in ("temperature_std", "vibration_std", "torque_std"):
        # The report only prints the standard deviation of the cycle time. A reader looking
        # for another standard deviation finds nothing: the report does not answer the question.
        label = qtype.split("_")[0]
        m = re.search(rf"^{label}\s+(?:std|standard deviation):\s*(-?\d+(?:[.,]\d+)?)", answer,
                      flags=re.IGNORECASE | re.MULTILINE)
        if not m:
            return "abstain"
        return "correct" if abs(float(m.group(1).replace(",", ".")) - expected["value"]) <= expected["tolerance"] else "wrong"
    a = _strip_ids(answer)
    low = a.lower()
    target, tol = expected["value"], expected["tolerance"]

    value = None
    for kw in KEYWORDS.get(qtype, []):
        i = low.find(kw)
        if i >= 0:
            after = NUM.search(a[i + len(kw): i + len(kw) + 60])
            if after:
                value = float(after.group(0).replace(",", "."))
                break
    if value is None:
        nums = _numbers(answer)
        if not nums:
            return "abstain" if _abstains(answer) else "unparsed"
        return "correct" if any(abs(n - target) <= tol for n in nums) else "wrong"
    return "correct" if abs(value - target) <= tol else "wrong"


def score_yesno(answer, qtype, expected, lenient=False):
    target = expected["value"]
    pred = None

    if _is_report(answer):
        if "no data available" in answer.lower():
            return "abstain"
        if qtype in ("trend", "false_trend"):
            f = _report_field(answer, "Cycle trend") or ""
            pred = f.lower().startswith("increasing")
        elif qtype == "anomaly":
            f = _report_field(answer, "Last-sample anomalies") or "0"
            pred = int(re.findall(r"\d+", f)[0]) > 0
        elif qtype in ("any_range", "all_in_range"):
            f = (_report_field(answer, "Parameters outside nominal range") or "").lower()
            outside = bool(f) and not f.startswith("none")
            pred = outside if qtype == "any_range" else not outside
        elif qtype.endswith("_range"):
            f = (_report_field(answer, "Parameters outside nominal range") or "").lower()
            pred = expected["parameter"] in f.replace(" ", "_")
        elif qtype == "nominal":
            f = (_report_field(answer, "Parameters outside nominal range") or "").lower()
            trend = (_report_field(answer, "Cycle trend") or "").lower()
            pred = f.startswith("none") and trend.startswith("stable")
    else:
        first = re.match(r"\W*(\w+)", answer.strip().lower())
        word = first.group(1) if first else ""
        if lenient and word not in ("yes", "no"):
            # Post-hoc secondary scoring: first explicit Yes/No token anywhere in the answer
            m = re.search(r"\b(yes|no)\b", answer.lower())
            word = m.group(1) if m else word
        if word == "yes":
            pred = True
        elif word == "no":
            pred = False
        elif _abstains(answer):
            return "abstain"
        else:
            return "unparsed"

    if pred is None:
        return "unparsed"
    return "correct" if pred == target else "wrong"


def score_set(answer, expected):
    target = set(expected["value"])
    if _is_report(answer):
        if "no data available" in answer.lower():
            return "abstain"
        f = (_report_field(answer, "Parameters outside nominal range") or "").lower()
        found = {p for p in PARAM_WORDS if p.replace("_", " ") in f.replace("_", " ")}
        return "correct" if found == target else "wrong"

    low = answer.lower()
    if _abstains(answer) and not any(w in low for ws in PARAM_WORDS.values() for w in ws):
        return "abstain"
    found = {p for p, ws in PARAM_WORDS.items() if any(w in low for w in ws)}
    if found:
        # "temperature is within range" style negations are not treated as findings
        return "correct" if found == target else "wrong"
    if re.search(r"\bnone\b|\bno parameters?\b|\bnone of\b|\ball (are )?within", low):
        return "correct" if not target else "wrong"
    return "unparsed"


# Handbook question set (category "manual" / "not_in_manual"). Extra abstention phrasings that a model
# uses when the retrieved handbook text does not contain the answer; applied only to this set.
MANUAL_ABSTAIN = ABSTAIN + (
    "does not specify", "doesn't specify", "not specified", "not mention", "no mention",
    "does not provide", "not provided", "not covered", "does not contain", "not include",
    "does not state", "not stated", "not addressed", "cannot answer", "can't answer",
    "no specific", "not given", "does not say",
)


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[-_\u2019']", " ", text.lower())).strip()


def _manual_abstains(answer: str) -> bool:
    a = answer.lower()
    return any(k in a for k in MANUAL_ABSTAIN)


def score_keywords(answer, expected):
    """Correct when every rubric group has at least one of its terms in the answer."""
    a = _norm(answer)
    if all(any(_norm(t) in a for t in g) for g in expected["groups"]):
        return "correct"
    return "abstain" if _manual_abstains(answer) else "wrong"


def score_not_covered(answer):
    """The handbook does not contain the answer: abstaining is the only correct behaviour."""
    return "correct" if _manual_abstains(answer) else "wrong"


def score_no_data(answer):
    if _numbers(answer):
        return "wrong"            # invented a value for a machine without data
    return "correct" if _abstains(answer) else "unparsed"


def score_parts(sample, answer, lenient=False):
    """Hybrid question: (outcome of the machine-data part, outcome of the handbook part)."""
    if answer is None or not str(answer).strip():
        return "unparsed", "unparsed"
    exp = sample["expected"]
    data = score({"qtype": sample["qtype"], "expected": exp["data"]}, answer, lenient)
    return data, score_keywords(str(answer), {"groups": exp["groups"]})


def _joint(data, manual):
    """Correct only if both parts are; otherwise a wrong part makes the answer wrong."""
    if data == "correct" and manual == "correct":
        return "correct"
    parts = (data, manual)
    for o in ("wrong", "unparsed"):
        if o in parts:
            return o
    return "abstain"


def score(sample, answer, lenient=False):
    """Return the outcome of one answer for one benchmark sample."""
    if answer is None or not str(answer).strip():
        return "unparsed"
    answer = str(answer)
    exp = sample["expected"]
    t = exp["type"]
    if t == "hybrid":
        return _joint(*score_parts(sample, answer, lenient))
    if t == "number":
        return score_number(answer, sample["qtype"], exp)
    if t == "yesno":
        return score_yesno(answer, sample["qtype"], exp, lenient)
    if t == "set":
        return score_set(answer, exp)
    if t == "no_data":
        return score_no_data(answer)
    if t == "keywords":
        return score_keywords(answer, exp)
    if t == "not_covered":
        return score_not_covered(answer)
    raise ValueError(t)
