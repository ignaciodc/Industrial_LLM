"""
Reproducible multi-model analysis for the paper.

    python -m experiments.analyze_multimodel [--dev DIR] [--free DIR] [--manual DIR] [--out DIR]

Reads the result CSVs of the three question sets (answers are re-scored from the stored text,
so the numbers never depend on the "outcome" column written at run time) and writes to --out:

  accuracy_<set>.csv   correct % (Wilson 95 % CI), wrong/abstain/unparsed % per model x mode
  paired_<set>.csv     exact McNemar tests, PROPOSED vs every other mode, per model, with the
                       Bonferroni-adjusted decision (family = all contrasts of that table)
  components.csv       the three component contrasts (evidence, validator, handbook), per set
                       and pooled over dev + free (in-scope questions), per model
  baselines.csv        majority-class ("always No") baseline on the Yes/No questions
  free_scope.csv       free set split into in-scope questions and out-of-evidence questions
  summary.md           the same tables in Markdown, to paste into the paper

Question sets: dev = 107 template questions (development set), free = 75 questions written by
the authors (test set), manual = 30 handbook questions. The pooled analysis is exploratory.
"""
import argparse
import json
import math
from pathlib import Path

import pandas as pd

from experiments.evaluate_machine_benchmark import mcnemar_exact, wilson
from experiments.machine_eval import score

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
DS = HERE / "datasets"
SETS = {
    "dev": (DS / "machine_benchmark.json", RES),
    "free": (DS / "machine_benchmark_free.json", RES / "machine_benchmark_free"),
    "manual": (DS / "machine_benchmark_manual.json", RES / "machine_benchmark_manual"),
}
ALPHA = 0.05


def load(name, rdir=None):
    ds, default = SETS[name]
    rdir = Path(rdir) if rdir else default
    samples = {s["id"]: s for s in json.loads(ds.read_text(encoding="utf-8"))}
    files = sorted(rdir.glob("machine_results_*.csv"))
    if not files:
        return None, samples
    df = pd.concat([pd.read_csv(f, keep_default_na=False) for f in files], ignore_index=True)
    df["outcome"] = [score(samples[q], a) for q, a in zip(df["question_id"], df["answer"])]
    df["set"] = name
    df["category"] = [samples[q]["category"] for q in df["question_id"]]
    return df, samples


def accuracy(df):
    rows = []
    for (model, mode), g in df.groupby(["model", "mode"]):
        n = len(g)
        c = g["outcome"].value_counts()
        k = int(c.get("correct", 0))
        lo, hi = wilson(k, n)
        rows.append({"model": model, "mode": mode, "n": n, "correct_%": round(100 * k / n, 1),
                     "ci95": f"[{100*lo:.1f}, {100*hi:.1f}]",
                     "wrong_%": round(100 * c.get("wrong", 0) / n, 1),
                     "abstain_%": round(100 * c.get("abstain", 0) / n, 1),
                     "unparsed_%": round(100 * c.get("unparsed", 0) / n, 1)})
    return pd.DataFrame(rows)


def pair(df, a, b):
    """Exact McNemar for mode a vs mode b on the questions both have, per model."""
    rows = []
    for model, g in df.groupby("model"):
        piv = g.pivot_table(index=["set", "question_id"], columns="mode", values="outcome", aggfunc="first")
        if a not in piv or b not in piv:
            continue
        both = piv[[a, b]].dropna()
        x, y = both[a] == "correct", both[b] == "correct"
        oa, ob = int((x & ~y).sum()), int((~x & y).sum())
        rows.append({"model": model, "contrast": f"{a} vs {b}", "n_pairs": len(both),
                     f"only_{a}": oa, f"only_{b}": ob, "p_exact_mcnemar": mcnemar_exact(oa, ob)})
    return pd.DataFrame(rows)


def to_md(table):
    """Markdown table without the optional 'tabulate' dependency."""
    cols = [str(c) for c in table.columns]
    rows = [[str(x) for x in r] for r in table.itertuples(index=False)]
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def with_bonferroni(t):
    if t.empty:
        return t
    t = t.copy()
    m = len(t)
    t["bonferroni_threshold"] = ALPHA / m
    t["significant_after_bonferroni"] = t["p_exact_mcnemar"] < ALPHA / m
    t["p_exact_mcnemar"] = t["p_exact_mcnemar"].map(lambda p: float(f"{p:.3g}"))
    return t


def main():
    ap = argparse.ArgumentParser()
    for s in SETS:
        ap.add_argument(f"--{s}", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=RES / "analysis")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    data, samples = {}, {}
    for s in SETS:
        d, sm = load(s, getattr(args, s))
        samples[s] = sm
        if d is not None:
            data[s] = d
    md = []

    def emit(title, table, name):
        table.to_csv(args.out / name, index=False)
        md.append(f"### {title}\n\n{to_md(table)}\n")

    # TOOL is model-independent: report it once and keep it out of the paired tests
    for s, d in data.items():
        llm = d[d["mode"] != "TOOL"]
        emit(f"Accuracy, {s} set", accuracy(d), f"accuracy_{s}.csv")
        contrasts = [m for m in sorted(llm["mode"].unique()) if m != "PROPOSED"]
        t = with_bonferroni(pd.concat([pair(llm, "PROPOSED", o) for o in contrasts], ignore_index=True))
        emit(f"Paired tests PROPOSED vs other modes, {s} set", t, f"paired_{s}.csv")

    # Component contrasts, per set and pooled dev + free (in-scope questions only)
    def in_scope(d):
        return d[d["category"] != "fact_not_in_evidence"]
    comp = []
    views = {s: d for s, d in data.items() if s != "manual"}
    for label, d in list(views.items()) + ([("dev+free (pooled, in scope)",
                                             pd.concat([in_scope(x) for x in views.values()]))] if len(views) > 1 else []):
        d = in_scope(d) if label in views else d
        d = d[d["mode"] != "TOOL"]
        for a, b, what in [("PROPOSED", "DATA", "evidence-only vs full"), ("PROPOSED", "NO_VALIDATOR", "validator"),
                           ("PROPOSED", "NO_HANDBOOK", "handbook"),
                           # same-template contrasts (only when the NEITHER mode was run):
                           ("NO_HANDBOOK", "NEITHER", "validator, same template (no handbook)"),
                           ("NO_VALIDATOR", "NEITHER", "handbook, same template (no validator)")]:
            if a not in set(d["mode"]) or b not in set(d["mode"]):
                continue
            t = pair(d, a, b)
            if not t.empty:
                t.insert(0, "component", what)
                t.insert(0, "set", label)
                comp.append(t.rename(columns={f"only_{a}": "only_PROPOSED", f"only_{b}": "only_other"}))
    if "manual" in data:
        d = data["manual"]
        for a, b, what in [("PROPOSED", "NO_HANDBOOK", "handbook"), ("RAG", "LLM", "RAG vs LLM-only"),
                           ("PROPOSED", "RAG", "PROPOSED vs RAG")]:
            t = pair(d[d["mode"] != "TOOL"], a, b)
            if not t.empty:
                t.insert(0, "component", what)
                t.insert(0, "set", "manual")
                comp.append(t.rename(columns={f"only_{a}": "only_first", f"only_{b}": "only_second"}))
    if comp:
        c = pd.concat(comp, ignore_index=True)
        c["bonferroni_threshold"] = ALPHA / 12
        c["significant_after_bonferroni"] = c["p_exact_mcnemar"] < ALPHA / 12
        c["p_exact_mcnemar"] = c["p_exact_mcnemar"].map(lambda p: float(f"{p:.3g}"))
        emit("Component contrasts (Bonferroni family of 12 = 4 models x 3 components, per row group)", c, "components.csv")

    # Majority-class baseline on Yes/No questions
    rows = []
    for s, sm in samples.items():
        yn = [x for x in sm.values() if x["expected"]["type"] == "yesno"]
        if not yn:
            continue
        for cat in sorted({x["category"] for x in yn}) + ["ALL"]:
            sub = [x for x in yn if cat == "ALL" or x["category"] == cat]
            yes = sum(1 for x in sub if x["expected"]["value"])
            rows.append({"set": s, "category": cat, "n_yes_no": len(sub), "expected_yes": yes,
                         "always_No_%": round(100 * (len(sub) - yes) / len(sub), 1),
                         "always_Yes_%": round(100 * yes / len(sub), 1)})
    emit("Majority-class baselines on Yes/No questions", pd.DataFrame(rows), "baselines.csv")

    # Free set: in-scope vs out-of-evidence
    if "free" in data:
        d = data["free"]
        d = d[d["mode"] != "TOOL"].copy()
        d["scope"] = ["out of evidence" if c == "fact_not_in_evidence" else "in scope" for c in d["category"]]
        rows = []
        for (model, mode, scope), g in d.groupby(["model", "mode", "scope"]):
            c = g["outcome"].value_counts()
            rows.append({"model": model, "mode": mode, "scope": scope, "n": len(g),
                         "correct_%": round(100 * c.get("correct", 0) / len(g), 1),
                         "wrong_%": round(100 * c.get("wrong", 0) / len(g), 1),
                         "abstain_%": round(100 * c.get("abstain", 0) / len(g), 1)})
        emit("Free set split by scope", pd.DataFrame(rows), "free_scope.csv")

    (args.out / "summary.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Tables written to {args.out}")


if __name__ == "__main__":
    main()
