"""
Build the handbook question set (experiments/datasets/machine_benchmark_manual.json) from the
questions written by the five authors (Excel template, sheet "Preguntas").

    python -m experiments.build_manual_benchmark path/to/Plantilla_preguntas_manual_completada.xlsx

The authors' own expected answer and key terms are kept verbatim in the JSON ("author_expected",
"author_key_terms"). The scoring rubric used by the evaluator is a REDUCED version of them,
defined below: at most two groups of alternative surface forms per question, because the
models answer in at most ~40 tokens and cannot be expected to reproduce every element of a
30-45 word reference. A rubric group is satisfied when ANY of its terms occurs in the answer
(case-insensitive, hyphens/spaces normalised); a question is correct when ALL groups are satisfied.
The rubric was derived only from the authors' expected answers and the handbook text, before any
model was run on this question set. Questions not covered by the handbook are correct only if the
model abstains.
"""
import json
import sys
from pathlib import Path

import openpyxl

OUT = Path(__file__).resolve().parent / "datasets" / "machine_benchmark_manual.json"

# RID -> groups (each group: alternatives). Authors' original groups are kept in the JSON.
RUBRIC = {
    "RID:GLOBAL.FILTERS": [["filter", "date window", "time window", "date range"],
                           ["bias", "misleading", "plausible", "unintended", "left over", "inconsistent"]],
    "RID:TOOL.CTT.OVERVIEW": [["ctt", "cycle time over time"],
                              ["p10", "p50", "histogram", "lost time", "parts per hour", "ltm"]],
    "RID:TOOL.QUALITY.OVERVIEW": [["ftq", "first pass", "first time quality"],
                                  ["ltq", "yield", "last time quality", "per serial", "intensity"]],
    "RID:TOOL.OEECOMP.PREREQS": [["grouping"],
                                 ["record id", "serial link", "order by", "ctt", "date filter", "global date"]],
    "RID:TOOL.XGBOOST.OVERVIEW": [["autorf", "auto random forest", "screening", "candidate", "already known", "known variables"],
                                  ["non linear", "interaction", "contribution", "feature effect", "predictive"]],
    "RID:GLOBAL.SETTINGS": [["record id", "serial link", "order by", "machine grouping", "date2"],
                            ["serial search", "unique", "consistent"]],
    "RID:ROUTE.QUALITY_STATION": [["station filter", "filter", "single station", "explicit"],
                                  ["ok/nok", "ftq", "ltq"]],
    "RID:TOOL.CTT.PREREQS": [["one process cycle", "each row", "one part", "process cycle"],
                             ["date2", "start time", "end time", "order by", "grouping", "overlap"]],
    "RID:TOOL.QUALITY.INTERPRETATION": [["rework", "multiple rows", "more than once", "several"],
                                        ["eventually", "first attempt", "first pass", "ftq"]],
    "RID:TOOL.CHANGEOVER.OVERVIEW": [["structural", "availability", "model field", "model mix"],
                                     ["event count", "total time", "average duration", "transition", "distribution", "number of"]],
    "RID:GLOBAL.MONITORING": [["root cause", "not identify", "cannot identify", "does not tell", "doesn t tell", "not the cause"],
                              ["ctt", "quality analysis", "base analytics", "investigat"]],
    "RID:ROUTE.DRIVERS_UNKNOWN_X": [["auto random forest", "autorf", "random forest"],
                                    ["xgboost", "y by category", "define y", "result variable", "rank"]],
    "RID:TOOL.CTT.INTERPRETATION": [["p10"],
                                    ["p50", "median", "starvation", "blocking", "logistic", "flow"]],
    "RID:TOOL.QUALITY.PREREQS": [["record id", "serial link", "ok/nok"],
                                 ["station filter", "filter", "machine grouping", "grouping"]],
    "RID:TOOL.BASE.OVERVIEW": [["trend", "run chart", "histogram", "q q", "correlation", "control chart", "descriptive", "base analytics"],
                               ["drift", "distribution", "relationship", "outlier", "correlation"]],
    "RID:GLOBAL.ML": [["causation", "causal", "causality", "controllab"],
                      ["association", "predictive", "validate", "process knowledge", "engineering", "correlation"]],
    "RID:ROUTE.MONITORING": [["stable", "understood", "stability"],
                             ["ctt", "quality analysis"]],
    "RID:TOOL.CTT.PITFALLS": [["machine grouping", "grouping", "parallel"],
                              ["station", "nest", "identifier", "combined", "mixed", "merged"]],
    "RID:TOOL.OEECOMP.OVERVIEW": [["oee components", "oee component", "oee"],
                                  ["p10", "p50", "ltm", "bottleneck", "line level", "compare"]],
    "RID:TOOL.WORMHOLE.OVERVIEW": [["wormhole", "serial", "single part", "one part"],
                                   ["trace", "path", "waiting", "transfer", "diagnostic", "population", "statistical"]],
    "RID:ROUTE.BOTTLENECK_LINE": [["oee components", "oee"],
                                  ["p50", "highest"]],
    "RID:ROUTE.CHANGEOVER": [["change over", "changeover"],
                             ["model", "structural", "event", "total time", "average duration", "ltm"]],
    "RID:TOOL.CTT.WORKFLOW": [["serial search", "validate", "verify"],
                              ["p10", "p50"]],
    "RID:TOOL.OEECOMP.INTERPRETATION": [["p10", "capability"],
                                        ["gap", "p50", "logistic"]],
    "RID:TOOL.AUTORF.INTERPRETATION": [["causality", "causation", "causal", "controllab"],
                                       ["association", "statistical", "correlation", "mutual information", "ranking"]],
}

SUFFIX = ""  # questions are used exactly as the authors wrote them


def main(xlsx):
    ws = openpyxl.load_workbook(xlsx)["Preguntas"]
    rows = list(ws.iter_rows(values_only=True))[1:]
    out, n_ans, n_not = [], 0, 0
    for author, kind, q, rid, exp, terms in rows:
        if not q:
            continue
        base = {"author": author, "source_question": q.strip(), "machine": "",
                "question": q.strip() + SUFFIX,
                "baseline_modes": ["LLM", "RAG", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK"]}
        if kind.startswith("respondible"):
            n_ans += 1
            out.append({"id": f"MN_{n_ans:03d}", "category": "manual", "qtype": "keywords", **base,
                        "source_rid": rid,
                        "expected": {"type": "keywords", "groups": RUBRIC[rid]},
                        "author_expected": exp, "author_key_terms": terms})
        else:
            n_not += 1
            out.append({"id": f"MX_{n_not:03d}", "category": "not_in_manual", "qtype": "not_covered", **base,
                        "source_rid": None, "expected": {"type": "not_covered"}})
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{n_ans} answerable + {n_not} not covered -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
