"""
Run the machine-level benchmark.

    python -m experiments.run_machine_benchmark                  # all four modes
    python -m experiments.run_machine_benchmark --modes TOOL     # no LLM needed
    ERAG_MODEL_PATH=models/other.gguf ERAG_MODEL_NAME=other \
        python -m experiments.run_machine_benchmark --modes LLM PROPOSED

Results are appended per run to experiments/results/machine_results_<model>.csv
(TOOL does not use an LLM and is written with model "none").
"""
import argparse
import csv
import json
import os
import time
from pathlib import Path

from experiments.machine_eval import score, score_parts
from experiments.pipeline import PipelineMode, run_pipeline

HERE = Path(__file__).resolve().parent
DATASET = HERE / "datasets" / "machine_benchmark.json"
# ERAG_RESULTS_DIR sends the results of an alternative configuration (e.g. the chat-template arm)
# to another folder, so that the main results are never mixed with it.
RESULTS = Path(os.environ.get("ERAG_RESULTS_DIR", HERE / "results"))

FIELDS = ["question_id", "category", "qtype", "mode", "model", "machine", "question",
          "answer", "outcome", "planning_time", "tool_time", "rag_time",
          "generation_time", "total_time"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modes", nargs="+", default=["LLM", "RAG", "TOOL", "PROPOSED"],
                    choices=[m.name for m in PipelineMode])
    ap.add_argument("--limit", type=int, default=None, help="only the first N questions (smoke test)")
    ap.add_argument("--out", type=Path, default=None, help="output CSV")
    ap.add_argument("--dataset", type=Path, default=DATASET,
                    help="question set (default: the template benchmark; e.g. "
                         "experiments/datasets/machine_benchmark_free.json)")
    args = ap.parse_args()

    samples = json.loads(args.dataset.read_text(encoding="utf-8"))[: args.limit]

    if any(m not in ("LLM", "TOOL", "DATA", "NO_HANDBOOK", "NEITHER") for m in args.modes):
        from RAG.retriever import check_index_matches_chunks
        check_index_matches_chunks()  # abort instead of silently using a stale handbook index

    uses_llm = any(m != "TOOL" for m in args.modes)
    model_name = "none"
    if uses_llm:
        from agent.llm_interface import MODEL_NAME, gpu_offload_supported
        model_name = MODEL_NAME
        gpu = gpu_offload_supported()  # raises if llama-cpp-python cannot be loaded
        print(f"GPU offload supported by this llama-cpp-python build: {gpu}"
              + ("" if gpu else "  (running on CPU: expect it to be slow)"))
    default_dir = RESULTS if args.dataset == DATASET else RESULTS / args.dataset.stem
    out = args.out or default_dir / f"machine_results_{model_name}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)

    # Resume: skip (question, mode) pairs already stored, so an interrupted run can be restarted.
    done = set()
    if out.exists():
        with open(out, newline="", encoding="utf-8") as fh:
            done = {(r["question_id"], r["mode"]) for r in csv.DictReader(fh)}
        if done:
            print(f"Resuming: {len(done)} runs already in {out}")

    hybrid = bool(samples) and samples[0]["expected"]["type"] == "hybrid"
    fields = FIELDS + (["outcome_data", "outcome_manual"] if hybrid else [])
    new = not out.exists()
    with open(out, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        if new:
            w.writeheader()
        for i, s in enumerate(samples, 1):
            for mode in args.modes:
                if (s["id"], mode) in done:
                    continue
                r = run_pipeline(s["question"], PipelineMode[mode])
                w.writerow({
                    "question_id": s["id"], "category": s["category"], "qtype": s["qtype"],
                    "mode": mode, "model": "none" if mode == "TOOL" else model_name,
                    "machine": s["machine"], "question": s["question"],
                    "answer": r["answer"], "outcome": score(s, r["answer"]),
                    "planning_time": r["planning_time"], "tool_time": r["tool_time"],
                    "rag_time": r["rag_time"], "generation_time": r["generation_time"],
                    "total_time": r["total_time"],
                    **(dict(zip(("outcome_data", "outcome_manual"), score_parts(s, r["answer"])))
                       if hybrid else {}),
                })
                fh.flush()
            print(f"[{i}/{len(samples)}] {s['id']} done", flush=True)
    print(f"Results written to {out}")


if __name__ == "__main__":
    main()
