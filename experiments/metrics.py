
"""
metrics.py

Compute the benchmark metrics used in the ESWA paper.

Input:
    experiments/results/validated_results.csv

Output:
    experiments/results/metrics.csv
"""

import csv
from pathlib import Path


INPUT_FILE = Path("experiments/results/validated_results.csv")
OUTPUT_FILE = Path("experiments/results/metrics.csv")


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def normalize(value):
    """
    Normalize CSV values before comparison.

    This prevents harmless differences such as:
        "correct"
        "Correct"
        "CORRECT"
        " correct "
    from being treated as different values.
    """

    if value is None:
        return ""

    return str(value).strip().lower()


def is_success(value):
    """
    Interpret the success field robustly.
    """

    return normalize(value) in {
        "true",
        "1",
        "yes",
        "success",
        "successful",
    }


def validation_value(value):
    """
    Normalize validation labels.
    """

    value = normalize(value)

    # Canonical values
    if value in {"correct", "partial", "incorrect"}:
        return value

    # Common harmless variants
    if value in {
        "fully correct",
        "fully_correct",
        "right",
        "valid",
    }:
        return "correct"

    if value in {
        "partially correct",
        "partially_correct",
        "partially correct answer",
    }:
        return "partial"

    if value in {
        "wrong",
        "invalid",
        "fully incorrect",
    }:
        return "incorrect"

    return value


# ---------------------------------------------------------
# Load
# ---------------------------------------------------------

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Validated results file not found: {INPUT_FILE}"
    )


with open(
    INPUT_FILE,
    newline="",
    encoding="utf-8"
) as file:

    rows = list(csv.DictReader(file))


if not rows:
    raise ValueError(
        f"No rows found in {INPUT_FILE}"
    )


# ---------------------------------------------------------
# Metrics by execution mode
# ---------------------------------------------------------

modes = sorted(
    {
        normalize(row.get("mode"))
        for row in rows
        if normalize(row.get("mode"))
    }
)


results = []


for mode in modes:

    subset = [
        row
        for row in rows
        if normalize(row.get("mode")) == mode
    ]

    total = len(subset)

    if total == 0:
        continue


    # -----------------------------------------------------
    # Normalize validation values once
    # -----------------------------------------------------

    validation_values = [
        validation_value(row.get("validation"))
        for row in subset
    ]


    # -----------------------------------------------------
    # Counts
    # -----------------------------------------------------

    successes = sum(
        is_success(row.get("success"))
        for row in subset
    )

    correct = sum(
        value == "correct"
        for value in validation_values
    )

    partial = sum(
        value == "partial"
        for value in validation_values
    )

    incorrect = sum(
        value == "incorrect"
        for value in validation_values
    )


    # -----------------------------------------------------
    # Average helper
    # -----------------------------------------------------

    def average(field):

        values = []

        for row in subset:

            try:

                value = row.get(field, "")

                if value is None:
                    continue

                value = str(value).strip()

                if not value:
                    continue

                values.append(float(value))

            except (TypeError, ValueError):

                continue


        if not values:
            return 0.0

        return sum(values) / len(values)


    # -----------------------------------------------------
    # Result
    # -----------------------------------------------------

    results.append({

        "mode": mode,

        "executions": total,

        "success_rate": round(
            successes / total,
            3
        ),

        "correct_rate": round(
            correct / total,
            3
        ),

        "partial_rate": round(
            partial / total,
            3
        ),

        "incorrect_rate": round(
            incorrect / total,
            3
        ),

        "planning_time": round(
            average("planning_time"),
            3
        ),

        "tool_time": round(
            average("tool_time"),
            3
        ),

        "rag_time": round(
            average("rag_time"),
            3
        ),

        "generation_time": round(
            average("generation_time"),
            3
        ),

        "total_time": round(
            average("total_time"),
            3
        )
    })


# ---------------------------------------------------------
# Save
# ---------------------------------------------------------

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)


with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)


# ---------------------------------------------------------
# Console summary
# ---------------------------------------------------------

print("=" * 60)
print("Benchmark metrics")
print("=" * 60)


for row in results:

    print(
        f"{row['mode']:10s}"
        f"  Success={row['success_rate']:.3f}"
        f"  Correct={row['correct_rate']:.3f}"
        f"  Partial={row['partial_rate']:.3f}"
        f"  Incorrect={row['incorrect_rate']:.3f}"
        f"  Latency={row['total_time']:.3f}s"
    )


print("=" * 60)
print(
    f"Metrics saved to {OUTPUT_FILE}"
)
print("=" * 60)



