# Industrial_LLM — Evidence-Aware RAG for Industrial Decision Support

Reference implementation and benchmark accompanying the article
*"Evidence-Aware Retrieval-Augmented Generation for Industrial Decision Support with Deterministic Machine Analytics"*
(submitted to *Expert Systems with Applications*).

![Pipeline](docs/fig1.png)

## What this is

A local, offline pipeline that answers questions about industrial machines by combining
three evidence sources before a small local LLM writes the answer:

1. **Rule-based planner** (`agent/planner.py`): extracts the machine identifier and the intent (cycle analysis, anomaly detection, parameter analysis) from the question.
2. **Deterministic analytics tool** (`agent/tool_router.py`, `analytics/`): computes cycle-time statistics, trends and z-score anomalies over a SQLite database.
3. **Evidence builder and lightweight hypothesis validator** (`agent/evidence_builder.py`, `agent/hypothesis_validator.py`): produces a structured evidence record (means, dispersion, least-squares cycle-time trend, last-sample z-score anomalies, parameters outside their nominal range) and annotates whether the hypothesis implied by the question is supported. The outcome is passed to the prompt as an annotation; it does not filter the evidence.
4. **Handbook retrieval** (`RAG/`): MiniLM (`all-MiniLM-L6-v2`) embeddings stored in SQLite, cosine similarity plus lexical re-ranking, top-2 chunks.
5. **Local LLM** (`agent/llm_interface.py`): one of four open-weight models (GGUF, Q4_K_M) through `llama-cpp-python`, `temperature=0`, `seed=42`.

The benchmark (`experiments/`) compares four execution modes (`LLM`, `RAG`, `TOOL`, `PROPOSED`) defined in `experiments/pipeline.py`. Three ablation variants of `PROPOSED` isolate the contribution of each component: `DATA` (LLM + machine evidence only), `NO_VALIDATOR` (without the hypothesis annotation) and `NO_HANDBOOK` (without the retrieved handbook sections). A fourth variant, `NEITHER`, uses the `PROPOSED` prompt template without annotation and handbook, so that the contrasts can be made within one template (`DATA` uses the simpler `TOOL` template).

Two further analyses are run by `scripts/run_ablation_and_chat.ps1`: the `NEITHER` mode on the main configuration, and a chat-template arm in which the same prompts are wrapped in each model's own chat template (`ERAG_CHAT_TEMPLATE=1`) with up to 128 generated tokens (`ERAG_MAX_TOKENS`); its results are written to `experiments/results_chat/` (`ERAG_RESULTS_DIR`).

A hybrid question set (`experiments/datasets/machine_benchmark_hybrid.json`, 36 questions written by the co-authors, each combining one quantity of a machine with one rule of the handbook) is built by `experiments/build_hybrid_benchmark.py` and run by `scripts/run_hybrid.ps1` in both configurations. The data part, the handbook part and the joint outcome are scored separately (`experiments/machine_eval.score_parts`). The machine identifier of seven questions was replaced to balance the data answers, before any model was run (documented in the builder; original text and machine kept in the JSON).

## Status and limitations (please read)

* Research prototype, not a production system.
* **Evaluation.** The main experiment is the *machine-level benchmark* (107 questions, every one names a machine; see below). Reference answers are computed directly from the database with an implementation independent from the pipeline, and answers are scored deterministically (no LLM judge). The numbers reported in the article are produced by `experiments/run_machine_benchmark.py` + `experiments/evaluate_machine_benchmark.py`; they are not repeated in this README so that there is a single source of truth.
* The TOOL baseline is a deterministic, non-generative report; it is an upper bound for the numeric and Yes/No questions by construction (its output is checked against the independent reference in `tests/`).
* Answers are limited to two sentences and `max_tokens=40`; context window `n_ctx=1024`.
* Synthetic data only. The nominal ranges (`config/nominal_ranges.json`) are the specification against which "outside its nominal range" is defined.

## Repository layout

```
agent/        planner, tool router, evidence builder, hypothesis validator, LLM interface, response formatter
analytics/    SQL-based KPIs, statistics, nominal ranges (specs.py)
RAG/          chunking, index building, retriever
database/     synthetic database: create_machine_db.py (seeded) + abnormal scenarios M9-M13 (abnormal_datas.py)
config/       nominal_ranges.json, intent_keywords.json
experiments/  pipeline.py (the four modes) and the machine-level benchmark
  datasets/   machine_benchmark.json (107 questions)
  results/    machine_results_<model>.csv and machine_tables/
legacy/       preliminary material not used in the article (see legacy/README.md)
index/        chunks2.jsonl (handbook chunks); vector_index.db is regenerated
tests/        offline tests (no LLM / embedding model needed)
main.py       command-line / interactive entry point
```

## Installation

```bash
git clone https://github.com/ignaciodc/Industrial_LLM.git
cd Industrial_LLM
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### External assets that are NOT in this repository

| Asset | Expected path | Why it is missing |
|---|---|---|
| Four GGUF models, quantisation Q4_K_M: `models/Hermes-3-Llama-3.1-8B-Q4_K_M.gguf` (bartowski/Hermes-3-Llama-3.1-8B-GGUF; label `hermes-3-8b`), `models/Qwen2.5-7B-Instruct-Q4_K_M.gguf` (bartowski/Qwen2.5-7B-Instruct-GGUF; `qwen2.5-7b`), `models/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf` (bartowski/Mistral-7B-Instruct-v0.3-GGUF; `mistral-7b`), `models/gemma-2-9b-it-Q4_K_M.gguf` (bartowski/gemma-2-9b-it-GGUF; `gemma-2-9b`) | Size (4-6 GB each) and model licences; download from Hugging Face. The active model is chosen with `ERAG_MODEL_PATH` and labelled with `ERAG_MODEL_NAME` |
| Equipment handbook PDF | `data/handbook.pdf` | Authors' own analytics manual of an industrial process-monitoring software suite (not redistributed); the extracted chunks are in `index/chunks2.jsonl` |
| SQLite databases | `data/machines.db`, `index/vector_index.db` | Generated by the scripts below |

## Reproducing the results

All commands are run from the repository root.

```bash
# 1. Synthetic database (M1-M3 seeded + scenarios M9-M13). Always rebuilt from scratch.
python database/create_machine_db.py            # --seed 42 by default

# 2. Handbook index (only needed for RAG / PROPOSED)
python RAG/build_index.py                       # uses index/chunks2.jsonl
#    (python RAG/make_chunks_new.py regenerates the chunks if you have the PDF)

# 3. Offline tests (no model needed)
python -m pytest -q tests

# 4. Machine-level benchmark
python -m experiments.generate_machine_benchmark      # regenerates the questions + references
python -m experiments.run_machine_benchmark --modes TOOL            # no LLM needed
python -m experiments.run_machine_benchmark                         # LLM, RAG, TOOL, PROPOSED
python -m experiments.evaluate_machine_benchmark                    # tables in experiments/results/machine_tables/

# Ablations (same planner, tool and evidence record; results are appended to the same CSV)
python -m experiments.run_machine_benchmark --modes DATA NO_VALIDATOR NO_HANDBOOK

# Another LLM (repeat step 4 with a different model; results go to machine_results_<name>.csv)
ERAG_MODEL_PATH=models/other-model.gguf ERAG_MODEL_NAME=other-model \
    python -m experiments.run_machine_benchmark --modes LLM PROPOSED

# 5. Interactive use
python main.py --mode PROPOSED -q "Is the temperature of machine M9 outside its nominal range?"
python main.py --mode TOOL     -q "What is the mean cycle time of machine M13?"
```

Generation uses `temperature=0` and `seed=42`. Exact token-level reproducibility still depends on the `llama-cpp-python` build, GPU/CPU back-end and model quantisation, which should be reported next to the results.

### Reproducibility checklist for the final release

- [x] `requirements-lock.txt` (exact environment of the reported run: Python 3.11, Windows, llama-cpp-python 0.3.4 CUDA 12.4 wheel, RTX 4060 Laptop 8 GB)
- [x] The four GGUF files (Q4_K_M) listed above, RTX 4060 Laptop GPU (8 GB)
- [x] `experiments/results/machine_results_*.csv` and `machine_tables/` committed
- [ ] tag the release and archive it on Zenodo (DOI in `CITATION.cff`)

## Citation

Please cite the article once published (see `CITATION.cff`). A Zenodo DOI for the archived release will be added here.

## License

Code: MIT (see `LICENSE`). The language-model weights (Llama 3.1/Hermes 3, Qwen2.5, Mistral, Gemma 2) and the equipment handbook are subject to their own licences and are not distributed here.
