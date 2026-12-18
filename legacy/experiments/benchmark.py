"""
benchmark.py

Execute the complete benchmark for the ESWA experiments.

For each benchmark question:
    - execute every allowed baseline
    - store the generated answer
    - store execution times
    - save results into CSV
"""

import csv
import json
from pathlib import Path


from experiments.pipeline import run_pipeline, PipelineMode

# ---------------------------------------------------------
# Paths
# ---------------------------------------------------------

DATASET_FILE = Path(
    "experiments/datasets/industrial_benchmark.json"
)

RESULTS_DIR = Path(
    "experiments/results"
)

RESULTS_FILE = RESULTS_DIR / "results.csv"


# ---------------------------------------------------------
# Dataset
# ---------------------------------------------------------

def load_dataset():

    with open(DATASET_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# ---------------------------------------------------------
# CSV
# ---------------------------------------------------------

CSV_HEADER = [

    "question_id",

    "category",

    "difficulty",

    "mode",

    "question",

    "machine",

    "success",

    "answer",

    "reference_answer",

    "planning_time",

    "tool_time",

    "rag_time",

    "generation_time",

    "total_time"

]


def create_results_file():

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with open(
        RESULTS_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(CSV_HEADER)


def append_result(row):

    with open(
        RESULTS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(row)


# ---------------------------------------------------------
# Execute one experiment
# ---------------------------------------------------------

def execute_sample(sample, mode_name):

    mode = PipelineMode[mode_name]

    result = run_pipeline(

        question=sample["question"],

        mode=mode

    )

    row = [

        sample["id"],

        sample["category"],

        sample["difficulty"],

        mode_name,

        sample["question"],

        sample["machine"],

        result["success"],

        result["answer"],

        sample["expected"]["reference_answer"],

        result["planning_time"],

        result["tool_time"],

        result["rag_time"],

        result["generation_time"],

        result["total_time"]

    ]

    append_result(row)

    return result

# ---------------------------------------------------------
# Main benchmark
# ---------------------------------------------------------

def main():

    dataset = load_dataset()

    create_results_file()

    total_runs = sum(
        len(sample["baseline_modes"])
        for sample in dataset
    )

    current_run = 1
    successful_runs = 0

    print("=" * 60)
    print("Industrial Benchmark")
    print("=" * 60)
    print(f"Questions : {len(dataset)}")
    print(f"Executions: {total_runs}")
    print("")

    for sample in dataset:

        print(f"[{sample['id']}] {sample['question']}")

        for mode in sample["baseline_modes"]:

            print(
                f"  ({current_run}/{total_runs}) "
                f"Running {mode}...",
                end=" "
            )

            try:

                result = execute_sample(sample, mode)

                if result["success"]:
                    successful_runs += 1
                    print("OK")

                else:
                    print("FAILED")

            except Exception as e:

                print(f"ERROR ({e})")

            current_run += 1

        print()

    print("=" * 60)
    print("Benchmark completed")
    print("=" * 60)
    print(f"Questions           : {len(dataset)}")
    print(f"Total executions    : {total_runs}")
    print(f"Successful runs     : {successful_runs}")
    print(f"Failed runs         : {total_runs - successful_runs}")
    print(f"Results saved to    : {RESULTS_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()