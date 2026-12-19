"""
Summarise the machine-level benchmark.

    python -m experiments.evaluate_machine_benchmark [results.csv ...] [--dataset FILE]

Without arguments all experiments/results/machine_results_*.csv are used.
Answers are re-scored from the stored text with experiments/machine_eval.py.

Outputs (experiments/results/machine_tables/):
  overall.csv      correct / wrong (hallucination) / abstain / unparsed per model and mode,
                   with 95 % Wilson intervals for the correct rate, and latency
  by_category.csv  the same, split by question category
  paired_tests.csv exact McNemar tests (PROPOSED vs every other mode, same model)
  *_lenient_posthoc.csv  secondary scoring that accepts the first Yes/No token anywhere (post-hoc)
"""
import argparse
import json
import math
from pathlib import Path

import pandas as pd

from experiments.machine_eval import score

HERE = Path(__file__).resolve().parent
DATASET = HERE / "datasets" / "machine_benchmark.json"
RESULTS = HERE / "results"
OUT = RESULTS / "machine_tables"


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def mcnemar_exact(b, c):
    """Two-sided exact binomial test on the discordant pairs."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def summarise(df, keys):
    rows = []
    for k, g in df.groupby(keys):
        n = len(g)
        counts = g["outcome"].value_counts()
        correct = int(counts.get("correct", 0))
        lo, hi = wilson(correct, n)
        row = dict(zip(keys, k if isinstance(k, tuple) else (k,)))
        row.update({
            "n": n,
            "correct_%": round(100 * correct / n, 1),
            "ci95_low_%": round(100 * lo, 1),
            "ci95_high_%": round(100 * hi, 1),
            "wrong_%": round(100 * counts.get("wrong", 0) / n, 1),
            "abstain_%": round(100 * counts.get("abstain", 0) / n, 1),
            "unparsed_%": round(100 * counts.get("unparsed", 0) / n, 1),
            "latency_mean_s": round(g["total_time"].mean(), 3),
            "latency_median_s": round(g["total_time"].median(), 3),
        })
        rows.append(row)
    return pd.DataFrame(rows)


def main():
    global OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", type=Path, help="result CSVs (default: all in the results folder)")
    ap.add_argument("--dataset", type=Path, default=DATASET,
                    help="question set the results belong to (default: the template benchmark)")
    ap.add_argument("--results-dir", type=Path, default=None,
                    help="folder with machine_results_*.csv (default: experiments/results, or "
                         "experiments/results/<dataset name> for another dataset)")
    args = ap.parse_args()
    custom = args.dataset != DATASET
    rdir = args.results_dir or (RESULTS / args.dataset.stem if custom else RESULTS)
    if custom:
        OUT = rdir / "tables"
    files = args.files or sorted(rdir.glob("machine_results_*.csv"))
    if not files:
        raise SystemExit(f"No machine_results_*.csv found in {rdir}. Run experiments.run_machine_benchmark first.")
    samples = {s["id"]: s for s in json.loads(args.dataset.read_text(encoding="utf-8"))}

    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df["answer"] = df["answer"].fillna("")
    df["outcome"] = [score(samples[q], a) for q, a in zip(df["question_id"], df["answer"])]

    OUT.mkdir(parents=True, exist_ok=True)
    lenient = df.copy()
    lenient["outcome"] = [score(samples[q], a, lenient=True) for q, a in zip(df["question_id"], df["answer"])]
    summarise(lenient, ["model", "mode"]).to_csv(OUT / "overall_lenient_posthoc.csv", index=False)
    summarise(lenient, ["model", "mode", "category"]).to_csv(OUT / "by_category_lenient_posthoc.csv", index=False)
    overall = summarise(df, ["model", "mode"])
    by_cat = summarise(df, ["model", "mode", "category"])
    overall.to_csv(OUT / "overall.csv", index=False)
    by_cat.to_csv(OUT / "by_category.csv", index=False)

    tests = []
    for model, gm in df.groupby("model"):
        piv = gm.pivot_table(index="question_id", columns="mode", values="outcome", aggfunc="first")
        if "PROPOSED" not in piv:
            continue
        for other in piv.columns:
            if other == "PROPOSED":
                continue
            both = piv[["PROPOSED", other]].dropna()
            a = both["PROPOSED"] == "correct"
            b = both[other] == "correct"
            only_p, only_o = int((a & ~b).sum()), int((~a & b).sum())
            tests.append({"model": model, "comparison": f"PROPOSED vs {other}", "n_pairs": len(both),
                          "only_PROPOSED_correct": only_p, "only_other_correct": only_o,
                          "p_value_exact_mcnemar": float(f"{mcnemar_exact(only_p, only_o):.3g}")})
    pd.DataFrame(tests).to_csv(OUT / "paired_tests.csv", index=False)

    pd.set_option("display.width", 200)
    print(overall.to_string(index=False))
    print(f"\nTables written to {OUT}")


if __name__ == "__main__":
    main()
