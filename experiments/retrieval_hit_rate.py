"""
Retrieval check on the handbook question set (no LLM involved, runs in seconds).

    python -m experiments.retrieval_hit_rate

For each answerable handbook question, is the section the authors wrote it from
(source_rid) among the top-k chunks returned by the retriever (k = 1, 2)? The pipeline uses k = 2.
Requires index/vector_index.db (python RAG/build_index.py) and the MiniLM model.
Writes experiments/results/machine_benchmark_manual/retrieval_hit_rate.csv.
"""
import csv
import json
from pathlib import Path

from RAG.retriever import check_index_matches_chunks, retrieve

HERE = Path(__file__).resolve().parent
DS = HERE / "datasets" / "machine_benchmark_manual.json"
OUT = HERE / "results" / "machine_benchmark_manual" / "retrieval_hit_rate.csv"


def main():
    check_index_matches_chunks()
    rows = []
    for s in json.loads(DS.read_text(encoding="utf-8")):
        if s["category"] != "manual":
            continue
        chunks = retrieve(s["question"], top_k=2)
        rids = [c.split("|")[0].strip() for c in chunks]
        rows.append({"question_id": s["id"], "source_rid": s["source_rid"],
                     "retrieved_1": rids[0] if rids else "", "retrieved_2": rids[1] if len(rids) > 1 else "",
                     "hit_at_1": int(bool(rids) and rids[0] == s["source_rid"]),
                     "hit_at_2": int(s["source_rid"] in rids)})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    n = len(rows)
    print(f"hit@1 = {sum(r['hit_at_1'] for r in rows)}/{n}   hit@2 = {sum(r['hit_at_2'] for r in rows)}/{n}")
    print(f"written to {OUT}")


if __name__ == "__main__":
    main()
