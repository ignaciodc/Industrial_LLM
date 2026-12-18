# ==========================================================
# statistics.py
#
# Generate all figures and tables for the ESWA article.
# ==========================================================

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# ==========================================================
# Configuration
# ==========================================================

RESULTS_DIR = Path("experiments/results")

VALIDATED_CSV = RESULTS_DIR / "validated_results.csv"
METRICS_CSV = RESULTS_DIR / "metrics.csv"

OUTPUT_DIR = RESULTS_DIR / "statistics"

FIGURES_DIR = OUTPUT_DIR / "figures"
TABLES_DIR = OUTPUT_DIR / "tables"


# ==========================================================
# Create output folders
# ==========================================================

FIGURES_DIR.mkdir(
    parents=True,
    exist_ok=True
)

TABLES_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================================
# Read benchmark results
# ==========================================================

if not VALIDATED_CSV.exists():
    raise FileNotFoundError(
        f"File not found: {VALIDATED_CSV}"
    )

if not METRICS_CSV.exists():
    raise FileNotFoundError(
        f"File not found: {METRICS_CSV}"
    )


validated_df = pd.read_csv(
    VALIDATED_CSV
)

metrics_df = pd.read_csv(
    METRICS_CSV
)


print("=" * 60)
print("Statistics")
print("=" * 60)

print(f"Validated rows : {len(validated_df)}")
print(f"Metrics rows   : {len(metrics_df)}")
print()

# ==========================================================
# Helper functions
# ==========================================================

def save_figure(filename):
    """
    Save current matplotlib figure.
    """

    output = FIGURES_DIR / filename

    plt.tight_layout()

    plt.savefig(
        output,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"Figure saved: {output}")


def percentage(series):
    """
    Convert counts to percentages.
    """

    total = series.sum()

    if total == 0:
        return series

    return 100 * series / total


def validation_distribution(df):
    """
    Return validation distribution.
    """

    counts = (
        df["validation"]
        .value_counts()
        .reindex(
            [
                "correct",
                "partial",
                "incorrect"
            ],
            fill_value=0
        )
    )

    return counts


def mode_distribution(df):
    """
    Validation distribution by execution mode.
    """

    table = pd.crosstab(
        df["mode"],
        df["validation"]
    )

    table = table.reindex(
        columns=[
            "correct",
            "partial",
            "incorrect"
        ],
        fill_value=0
    )

    return table


def validation_type_distribution(df):
    """
    Distribution of validation types.
    """

    table = pd.crosstab(
        df["validation_type"],
        df["validation"]
    )

    table = table.reindex(
        columns=[
            "correct",
            "partial",
            "incorrect"
        ],
        fill_value=0
    )

    return table


def average_scores(df):
    """
    Average semantic metrics by mode.
    """

    return (
        df.groupby("mode")[
            [
                "semantic_similarity",
                "keyword_coverage",
                "combined_score"
            ]
        ]
        .mean()
        .round(3)
    )


def average_times(df):
    """
    Average execution times.
    """

    return df[
        [
            "mode",
            "planning_time",
            "tool_time",
            "rag_time",
            "generation_time",
            "total_time"
        ]
    ].copy()


def color_for_validation(label):

    colors = {
        "correct": "#4CAF50",
        "partial": "#FFC107",
        "incorrect": "#F44336"
    }

    return colors.get(label, "#808080")


def color_for_mode(mode):

    colors = {
        "llm": "#9E9E9E",
        "rag": "#2196F3",
        "proposed": "#4CAF50"
    }

    return colors.get(mode.lower(), "#808080")


def sort_modes(df):
    """
    Always display methods in the same order.
    """

    order = [
        "llm",
        "rag",
        "proposed"
    ]

    return (
        df.set_index("mode")
        .reindex(order)
        .reset_index()
    )

# ==========================================================
# Figures
# ==========================================================

# ----------------------------------------------------------
# Figure 1
# Validation rates by method
# ----------------------------------------------------------

def figure_success_rates():

    df = sort_modes(metrics_df)

    categories = [
        "correct_rate",
        "partial_rate",
        "incorrect_rate"
    ]

    labels = [
        "Correct",
        "Partial",
        "Incorrect"
    ]

    x = range(len(df))

    width = 0.22

    plt.figure(figsize=(8,5))

    for i, (col, label) in enumerate(zip(categories, labels)):

        plt.bar(
            [p + (i-1)*width for p in x],
            df[col],
            width=width,
            label=label
        )

    plt.xticks(
        x,
        df["mode"].str.upper()
    )

    plt.ylabel("Rate")

    plt.title("Validation performance")

    plt.ylim(0,1)

    plt.legend()

    save_figure("figure1_validation_rates.png")


# ----------------------------------------------------------
# Figure 2
# Success rate
# ----------------------------------------------------------

def figure_success_rate():

    df = sort_modes(metrics_df)

    plt.figure(figsize=(7,5))

    plt.bar(
        df["mode"].str.upper(),
        df["success_rate"]
    )

    plt.ylabel("Success")

    plt.ylim(0,1)

    plt.title("Execution success rate")

    save_figure("figure2_success_rate.png")


# ----------------------------------------------------------
# Figure 3
# Average latency
# ----------------------------------------------------------

def figure_latency():

    df = sort_modes(metrics_df)

    plt.figure(figsize=(7,5))

    plt.bar(
        df["mode"].str.upper(),
        df["total_time"]
    )

    plt.ylabel("Seconds")

    plt.title("Average latency")

    save_figure("figure3_latency.png")


# ----------------------------------------------------------
# Figure 4
# Combined score
# ----------------------------------------------------------

def figure_combined_score():

    data = (
        validated_df
        .groupby("mode")["combined_score"]
        .mean()
        .reset_index()
    )

    data = sort_modes(data)

    plt.figure(figsize=(7,5))

    plt.bar(
        data["mode"].str.upper(),
        data["combined_score"]
    )

    plt.ylabel("Combined score")

    plt.ylim(0,1)

    plt.title("Average combined score")

    save_figure("figure4_combined_score.png")


# ----------------------------------------------------------
# Figure 5
# Semantic similarity
# ----------------------------------------------------------

def figure_semantic_similarity():

    data = (
        validated_df
        .groupby("mode")["semantic_similarity"]
        .mean()
        .reset_index()
    )

    data = sort_modes(data)

    plt.figure(figsize=(7,5))

    plt.bar(
        data["mode"].str.upper(),
        data["semantic_similarity"]
    )

    plt.ylabel("Semantic similarity")

    plt.ylim(0,1)

    plt.title("Average semantic similarity")

    save_figure("figure5_semantic_similarity.png")


# ----------------------------------------------------------
# Figure 6
# Keyword coverage
# ----------------------------------------------------------

def figure_keyword_coverage():

    data = (
        validated_df
        .groupby("mode")["keyword_coverage"]
        .mean()
        .reset_index()
    )

    data = sort_modes(data)

    plt.figure(figsize=(7,5))

    plt.bar(
        data["mode"].str.upper(),
        data["keyword_coverage"]
    )

    plt.ylabel("Keyword coverage")

    plt.ylim(0,1)

    plt.title("Average keyword coverage")

    save_figure("figure6_keyword_coverage.png")


# ----------------------------------------------------------
# Figure 7
# Validation distribution
# ----------------------------------------------------------

def figure_validation_distribution():

    table = mode_distribution(validated_df)

    table = table.reindex(
        ["llm","rag","proposed"]
    )

    table.plot(
        kind="bar",
        figsize=(8,5)
    )

    plt.ylabel("Samples")

    plt.title("Validation distribution")

    plt.xticks(rotation=0)

    save_figure("figure7_validation_distribution.png")


# ----------------------------------------------------------
# Figure 8
# Validation types
# ----------------------------------------------------------

def figure_validation_types():

    table = validation_type_distribution(validated_df)

    table.plot(
        kind="bar",
        figsize=(9,5)
    )

    plt.ylabel("Samples")

    plt.title("Validation types")

    plt.xticks(rotation=45, ha="right")

    save_figure("figure8_validation_types.png")

    def figure_semantic_distribution():

        plt.figure(figsize=(8,5))

        data = []
        labels = []

        for mode in ["llm","rag","proposed"]:

            subset = validated_df[
                validated_df["mode"].str.lower()==mode
            ]

            values = pd.to_numeric(
                subset["semantic_similarity"],
                errors="coerce"
            ).dropna()

            if len(values)>0:
                data.append(values)
                labels.append(mode.upper())

        if len(data)==0:
            print("No semantic similarity data.")
            return

        bp = plt.boxplot(data)

        plt.xticks(
            range(1, len(labels)+1),
            labels
        )

        plt.title("Semantic similarity")
        plt.ylabel("Similarity")

        plt.tight_layout()

        plt.savefig(
            FIGURES_DIR /
            "figure5_semantic_distribution.png",
            dpi=300
        )

        plt.close()


def figure_semantic_distribution():

    plt.figure(figsize=(8,5))

    data = []
    labels = []

    for mode in ["llm","rag","proposed"]:

        subset = validated_df[
            validated_df["mode"].str.lower()==mode
        ]

        values = pd.to_numeric(
            subset["semantic_similarity"],
            errors="coerce"
        ).dropna()

        if len(values)>0:
            data.append(values)
            labels.append(mode.upper())

    if len(data)==0:
        print("No semantic similarity data.")
        return

    bp = plt.boxplot(data)

    plt.xticks(
        range(1, len(labels)+1),
        labels
    )

    plt.title("Semantic similarity")
    plt.ylabel("Similarity")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR /
        "figure5_semantic_distribution.png",
        dpi=300
    )

    plt.close()


def figure_keyword_distribution():

    plt.figure(figsize=(8,5))

    data = []
    labels = []

    for mode in ["llm","rag","proposed"]:

        subset = validated_df[
            validated_df["mode"].str.lower()==mode
        ]

        values = pd.to_numeric(
            subset["keyword_coverage"],
            errors="coerce"
        ).dropna()

        if len(values)>0:
            data.append(values)
            labels.append(mode.upper())

    if len(data)==0:
        print("No keyword coverage data.")
        return

    bp = plt.boxplot(data)

    plt.xticks(
        range(1, len(labels)+1),
        labels
    )

    plt.title("Keyword coverage")
    plt.ylabel("Coverage")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR /
        "figure6_keyword_distribution.png",
        dpi=300
    )

    plt.close()

    # ==========================================================
# Tables
# ==========================================================

# ----------------------------------------------------------
# Table 1
# Benchmark metrics (paper table)
# ----------------------------------------------------------

def table_metrics():

    df = sort_modes(metrics_df)

    output = TABLES_DIR / "table1_metrics.csv"

    df.to_csv(
        output,
        index=False
    )

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 2
# Validation counts
# ----------------------------------------------------------

def table_validation_counts():

    table = pd.crosstab(
        validated_df["mode"],
        validated_df["validation"]
    )

    table = table.reindex(
        index=["llm", "rag", "proposed"],
        columns=["correct", "partial", "incorrect"],
        fill_value=0
    )

    output = TABLES_DIR / "table2_validation_counts.csv"

    table.to_csv(output)

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 3
# Mean semantic metrics
# ----------------------------------------------------------

def table_semantic_metrics():

    table = (
        validated_df
        .groupby("mode")[
            [
                "semantic_similarity",
                "keyword_coverage",
                "combined_score"
            ]
        ]
        .mean()
        .round(3)
    )

    table = table.reindex(
        ["llm", "rag", "proposed"]
    )

    output = TABLES_DIR / "table3_semantic_metrics.csv"

    table.to_csv(output)

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 4
# Validation by question type
# ----------------------------------------------------------

def table_validation_type():

    table = pd.crosstab(
        validated_df["validation_type"],
        validated_df["validation"]
    )

    table = table.reindex(
        columns=[
            "correct",
            "partial",
            "incorrect"
        ],
        fill_value=0
    )

    output = TABLES_DIR / "table4_validation_type.csv"

    table.to_csv(output)

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 5
# Validation by benchmark category
# ----------------------------------------------------------

def table_category_results():

    table = pd.crosstab(
        validated_df["category"],
        validated_df["validation"]
    )

    table = table.reindex(
        columns=[
            "correct",
            "partial",
            "incorrect"
        ],
        fill_value=0
    )

    output = TABLES_DIR / "table5_category_results.csv"

    table.to_csv(output)

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 6
# Difficulty analysis
# ----------------------------------------------------------

def table_difficulty():

    table = pd.crosstab(
        validated_df["difficulty"],
        validated_df["validation"]
    )

    table = table.reindex(
        columns=[
            "correct",
            "partial",
            "incorrect"
        ],
        fill_value=0
    )

    output = TABLES_DIR / "table6_difficulty.csv"

    table.to_csv(output)

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 7
# Average execution times
# ----------------------------------------------------------

def table_latency():

    table = (
        metrics_df[
            [
                "mode",
                "planning_time",
                "tool_time",
                "rag_time",
                "generation_time",
                "total_time"
            ]
        ]
        .copy()
    )

    table = sort_modes(table)

    output = TABLES_DIR / "table7_latency.csv"

    table.to_csv(
        output,
        index=False
    )

    print(f"Table saved: {output}")


# ----------------------------------------------------------
# Table 8
# Complete validated benchmark
# ----------------------------------------------------------

def table_full_results():

    columns = [
        "question_id",
        "category",
        "difficulty",
        "mode",
        "validation",
        "semantic_similarity",
        "keyword_coverage",
        "combined_score",
        "total_time"
    ]

    existing = [
        c for c in columns
        if c in validated_df.columns
    ]

    output = TABLES_DIR / "table8_full_results.csv"

    validated_df[
        existing
    ].to_csv(
        output,
        index=False
    )

    print(f"Table saved: {output}")

    # ==========================================================
# Main
# ==========================================================

def main():

    print("=" * 60)
    print("Generating statistics")
    print("=" * 60)

    # ------------------------------------------------------
    # Figures
    # ------------------------------------------------------

    figure_success_rates()
    figure_success_rate()
    figure_latency()
    figure_combined_score()
    figure_semantic_similarity()
    figure_keyword_coverage()
    figure_validation_distribution()
    figure_validation_types()

    figure_semantic_distribution()

    figure_keyword_distribution()
    # ------------------------------------------------------
    # Tables
    # ------------------------------------------------------

    table_metrics()
    table_validation_counts()
    table_semantic_metrics()
    table_validation_type()
    table_category_results()
    table_difficulty()
    table_latency()
    table_full_results()

    print()
    print("=" * 60)
    print("Statistics successfully generated")
    print("=" * 60)
    print(f"Figures : {FIGURES_DIR}")
    print(f"Tables  : {TABLES_DIR}")
    print("=" * 60)


# ==========================================================
# Entry point
# ==========================================================

if __name__ == "__main__":
    main()