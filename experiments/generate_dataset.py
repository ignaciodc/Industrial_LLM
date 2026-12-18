
"""
generate_dataset.py

Generate the benchmark dataset used in the ESWA experiments.

Input
-----
experiments/datasets/knowledge_graph.json

Output
------
experiments/datasets/industrial_benchmark.json
"""

import json
import random
from pathlib import Path


# ---------------------------------------------------------
# Reproducibility
# ---------------------------------------------------------

random.seed(42)


INPUT_FILE = Path(
    "experiments/datasets/knowledge_graph.json"
)

OUTPUT_FILE = Path(
    "experiments/datasets/industrial_benchmark.json"
)


# ---------------------------------------------------------
# Benchmark configuration
# ---------------------------------------------------------

CATEGORY_TARGETS = {

    "manual": 15,

    "database": 17,

    "analytics": 17,

    "hybrid": 14,

    "robustness": 10,

    "interpretation": 3,

    "validation": 4

}

TOTAL_QUESTIONS = sum(
    CATEGORY_TARGETS.values()
)

MACHINES = [

    "M1",
    "M2",
    "M3",
    "M4",
    "M5"

]


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def random_machine():

    return random.choice(MACHINES)


def clean(text):

    if not text:

        return ""

    return " ".join(
        str(text).split()
    )


def first_sentence(text):

    text = clean(text)

    if not text:

        return ""

    for separator in [".", "\n", ";"]:

        if separator in text:

            return (
                text
                .split(separator)[0]
                .strip()
            )

    return text


def has_text(node, field):

    value = clean(
        node.get(field, "")
    )

    return bool(value)


def unique_strings(values):

    result = []

    seen = set()

    for value in values:

        value = clean(value)

        if not value:

            continue

        key = value.lower()

        if key in seen:

            continue

        seen.add(key)

        result.append(value)

    return result


# ---------------------------------------------------------
# Reference answer
# ---------------------------------------------------------

def build_reference_answer(
    node,
    question,
    category
):
    """
    Build the reference answer from the field that actually
    corresponds to the generated question.

    The question determines which handbook field is relevant.
    This avoids using a category-level fallback such as
    always taking "inputs" for every database question.
    """

    question_clean = clean(
        question
    ).lower()

    # -----------------------------------------------------
    # Workflow / NEXT questions
    # -----------------------------------------------------

    workflow_phrases = [

        "after completing",

        "after using",

        "recommended next",

        "recommended after",

        "which tool is recommended after",

        "which analysis normally follows",

        "what should be done next",

        "next analytical step",

        "what follows",

        "what comes next"

    ]

    if any(
        phrase in question_clean
        for phrase in workflow_phrases
    ):

        value = clean(
            node.get("next_text", "")
        )

        if value:

            return value

        next_tools = node.get(
            "next_tools",
            []
        )

        if next_tools:

            return clean(
                ", ".join(
                    str(x)
                    for x in next_tools
                )
            )

    # -----------------------------------------------------
    # INPUT questions
    # -----------------------------------------------------

    if (

        "what inputs" in question_clean

        or "what data is needed"
        in question_clean

        or "inputs are required"
        in question_clean

    ):

        value = clean(
            node.get("inputs", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # OUTPUT questions
    # -----------------------------------------------------

    if (

        "what outputs"
        in question_clean

        or "what information"
        in question_clean

        or (
            "what does"
            in question_clean
            and "provide"
            in question_clean
        )

    ):

        value = clean(
            node.get("output", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # VALIDATION questions
    # -----------------------------------------------------

    if (

        "validated"
        in question_clean

        or "validation procedure"
        in question_clean

        or "verify that"
        in question_clean

        or "reliable results"
        in question_clean

        or "verify whether"
        in question_clean

    ):

        value = clean(
            node.get("validation", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # INTERPRETATION questions
    # -----------------------------------------------------

    if (

        "interpreted"
        in question_clean

        or "correct interpretation"
        in question_clean

        or "what conclusions"
        in question_clean

        or "interpret the results"
        in question_clean

    ):

        value = clean(
            node.get("interpretation", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # PITFALL questions
    # -----------------------------------------------------

    if (

        "mistakes"
        in question_clean

        or "incorrect conclusions"
        in question_clean

        or "pitfalls"
        in question_clean

        or "avoid"
        in question_clean

        or "failure mode"
        in question_clean

        or "robust"
        in question_clean

    ):

        value = clean(
            node.get("pitfalls", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # WHEN-TO-USE questions
    # -----------------------------------------------------

    if (

        "when should"
        in question_clean

        or "analytical scenario"
        in question_clean

        or (
            "recommended"
            in question_clean
            and "scenario"
            in question_clean
        )

        or "when is"
        in question_clean

    ):

        value = clean(
            node.get("when_to_use", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # EXAMPLES
    # -----------------------------------------------------

    if (

        "give an example"
        in question_clean

        or "typically used"
        in question_clean

    ):

        value = clean(
            node.get("examples", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # PREREQUISITES
    # -----------------------------------------------------

    if (

        "prerequisites"
        in question_clean

        or "what should be checked before"
        in question_clean

        or "before running"
        in question_clean

        or "before using"
        in question_clean

    ):

        value = clean(
            node.get("prereqs", "")
        )

        if value:

            return value

    # -----------------------------------------------------
    # Conservative fallback
    # -----------------------------------------------------

    fallback = [

        "output",

        "inputs",

        "validation",

        "interpretation",

        "pitfalls",

        "next_text",

        "when_to_use",

        "examples",

        "prereqs"

    ]

    for field in fallback:

        value = clean(
            node.get(field, "")
        )

        if value:

            return value

    return clean(
        node.get("text", "")
    )


# ---------------------------------------------------------
# Dataset helper
# ---------------------------------------------------------

def add_question(

    dataset,

    category,

    reasoning_type,

    difficulty,

    question,

    node,

    baseline_modes,

    requires_machine=False,

    machine=None

):

    question = clean(
        question
    )

    if not question:

        return False

    reference_answer = build_reference_answer(
        node,
        question,
        category
    )

    if not reference_answer:

        return False

    dataset.append({

        "id": (
            f"{category[:3].upper()}_"
            f"{len(dataset) + 1:03d}"
        ),

        "category": category,

        "reasoning_type": reasoning_type,

        "difficulty": difficulty,

        "question": question,

        "machine": (
            machine
            if requires_machine
            else None
        ),

        "requires_machine": (
            requires_machine
        ),

        "baseline_modes": baseline_modes,

        "expected": {

            "chunk_id": node["chunk_id"],

            "rid": node["rid"],

            "tool": node["tool"],

            "topic": node["topic"],

            "sources": [

                "manual"

            ],

            "next_tools": node.get(
                "next_tools",
                []
            ),

            "reference_answer": (
                reference_answer
            )

        }

    })

    return True


# ---------------------------------------------------------
# Node selection
# ---------------------------------------------------------

def sample(nodes, condition):

    return [

        node

        for node in nodes

        if condition(node)

    ]


def balanced_sample(
    nodes,
    amount
):

    if not nodes or amount <= 0:

        return []

    nodes = list(nodes)

    if len(nodes) >= amount:

        return random.sample(
            nodes,
            amount
        )

    result = []

    while len(result) < amount:

        shuffled = nodes[:]

        random.shuffle(
            shuffled
        )

        result.extend(
            shuffled
        )

    return result[:amount]


# ---------------------------------------------------------
# Duplicate detection
# ---------------------------------------------------------

def question_key(
    category,
    question
):

    return (

        category.strip().lower(),

        clean(question).lower()

    )


def remove_duplicates(dataset):

    seen = set()

    result = []

    for item in dataset:

        key = question_key(

            item["category"],

            item["question"]

        )

        if key in seen:

            continue

        seen.add(key)

        result.append(item)

    return result


# ---------------------------------------------------------
# Candidate generation
# ---------------------------------------------------------

def candidates_for_category(
    node,
    category
):
    """
    Return all valid question candidates for one node.

    The candidate wording is always tied to an existing
    handbook field. No synthetic answer content is created.
    """

    tool = node.get(
        "tool",
        "the tool"
    )

    candidates = []

    # -----------------------------------------------------
    # Manual
    # -----------------------------------------------------

    if category == "manual":

        if has_text(
            node,
            "when_to_use"
        ):

            candidates.append(
                f"When should {tool} be used?"
            )

        if has_text(
            node,
            "prereqs"
        ):

            candidates.append(
                f"What prerequisites should be verified before using {tool}?"
            )

        if has_text(
            node,
            "output"
        ):

            candidates.append(
                f"What information does {tool} provide?"
            )

        if has_text(
            node,
            "pitfalls"
        ):

            candidates.append(
                f"What mistakes should be avoided when using {tool}?"
            )

        if has_text(
            node,
            "examples"
        ):

            candidates.append(
                f"Give an example of when {tool} should be applied."
            )

        if not candidates:

            candidates.append(
                f"What is {tool}?"
            )

    # -----------------------------------------------------
    # Database
    # -----------------------------------------------------

    elif category == "database":

        if has_text(
            node,
            "inputs"
        ):

            candidates.append(
                f"What inputs are required for {tool}?"
            )

        if has_text(
            node,
            "prereqs"
        ):

            candidates.append(
                f"What should be checked before running {tool}?"
            )

        if has_text(
            node,
            "validation"
        ):

            candidates.append(
                f"How can the results of {tool} be validated?"
            )

        if has_text(
            node,
            "output"
        ):

            candidates.append(
                f"What outputs are expected from {tool}?"
            )

        if not candidates:

            candidates.append(
                f"What data is needed for {tool}?"
            )

    # -----------------------------------------------------
    # Analytics
    # -----------------------------------------------------

    elif category == "analytics":

        if has_text(
            node,
            "interpretation"
        ):

            candidates.append(
                f"How should the results of {tool} be interpreted?"
            )

        if has_text(
            node,
            "pitfalls"
        ):

            candidates.append(
                f"What common mistakes lead to incorrect conclusions when using {tool}?"
            )

        if has_text(
            node,
            "validation"
        ):

            candidates.append(
                f"How can you verify that the analysis produced by {tool} is correct?"
            )

        if has_text(
            node,
            "examples"
        ):

            candidates.append(
                f"According to the handbook, how is {tool} typically used?"
            )

        if has_text(
            node,
            "when_to_use"
        ):

            candidates.append(
                f"In which analytical scenario is {tool} recommended?"
            )

        if not candidates:

            candidates.append(
                f"Explain the purpose of {tool}."
            )

    # -----------------------------------------------------
    # Hybrid / workflow
    # -----------------------------------------------------

    elif category == "hybrid":

        if has_text(
            node,
            "next_text"
        ):

            candidates.extend([

                (
                    f"After completing {tool}, "
                    "what should be done next?"
                ),

                (
                    f"What is the recommended next analytical "
                    f"step after using {tool}?"
                )

            ])

        if node.get(
            "next_tools",
            []
        ):

            candidates.append(
                f"Which tool is recommended after {tool}?"
            )

        if has_text(
            node,
            "when_to_use"
        ):

            candidates.append(
                f"Which analysis normally follows {tool} in a complete workflow?"
            )

    # -----------------------------------------------------
    # Robustness
    # -----------------------------------------------------

    elif category == "robustness":

        if has_text(
            node,
            "pitfalls"
        ):

            candidates.extend([

                f"What mistakes should be avoided when using {tool}?",

                f"What pitfalls can make the results of {tool} unreliable?",

                f"What can cause incorrect conclusions when using {tool}?"

            ])

        if has_text(
            node,
            "validation"
        ):

            candidates.extend([

                f"How can the results of {tool} be validated?",

                f"What validation step helps confirm that {tool} produced reliable results?"

            ])

        if has_text(
            node,
            "prereqs"
        ):

            candidates.append(
                f"What should be checked before using {tool} to avoid invalid results?"
            )

    # -----------------------------------------------------
    # Interpretation
    # -----------------------------------------------------

    elif category == "interpretation":

        if has_text(
            node,
            "interpretation"
        ):

            candidates.extend([

                (
                    f"How should the results produced by "
                    f"{tool} be interpreted?"
                ),

                (
                    f"What is the correct interpretation "
                    f"of the output of {tool}?"
                ),

                (
                    f"What conclusions can be drawn "
                    f"from {tool}?"
                )

            ])

    # -----------------------------------------------------
    # Validation
    # -----------------------------------------------------

    elif category == "validation":

        if has_text(
            node,
            "validation"
        ):

            candidates.extend([

                (
                    f"How can the results obtained with "
                    f"{tool} be validated?"
                ),

                (
                    f"What validation procedure is "
                    f"recommended for {tool}?"
                ),

                (
                    f"How do you know whether "
                    f"{tool} has produced reliable results?"
                )

            ])

    return unique_strings(
        candidates
    )


# ---------------------------------------------------------
# Category metadata
# ---------------------------------------------------------

CATEGORY_CONFIG = {

    "manual": {

        "reasoning_type": "lookup",

        "difficulty": "easy",

        "baseline_modes": [
            "LLM"
        ]

    },

    "database": {

        "reasoning_type": "lookup",

        "difficulty": "easy",

        "baseline_modes": [
            "LLM"
        ]

    },

    "analytics": {

        "reasoning_type": "analytical",

        "difficulty": "medium",

        "baseline_modes": [
            "LLM",
            "RAG"
        ]

    },

    "hybrid": {

        "reasoning_type": "multi_step",

        "difficulty": "hard",

        "baseline_modes": [
            "RAG",
            "PROPOSED"
        ]

    },

    "robustness": {

        "reasoning_type": "robustness",

        "difficulty": "hard",

        "baseline_modes": [
            "LLM",
            "RAG",
            "PROPOSED"
        ]

    },

    "interpretation": {

        "reasoning_type": "interpretation",

        "difficulty": "medium",

        "baseline_modes": [
            "LLM",
            "RAG"
        ]

    },

    "validation": {

        "reasoning_type": "validation",

        "difficulty": "medium",

        "baseline_modes": [
            "LLM",
            "RAG",
            "PROPOSED"
        ]

    }

}


# ---------------------------------------------------------
# Build category candidate pools
# ---------------------------------------------------------

def build_candidate_pool(
    nodes,
    category
):

    pool = []

    for node in nodes:

        candidates = candidates_for_category(
            node,
            category
        )

        for question in candidates:

            pool.append(
                (
                    question,
                    node
                )
            )

    random.shuffle(
        pool
    )

    return pool


# ---------------------------------------------------------
# Add category questions
# ---------------------------------------------------------

def add_category_questions(
    dataset,
    nodes,
    category,
    target
):

    config = CATEGORY_CONFIG[
        category
    ]

    pool = build_candidate_pool(
        nodes,
        category
    )

    added = 0

    for question, node in pool:

        if added >= target:

            break

        key = question_key(
            category,
            question
        )

        existing = {

            question_key(
                item["category"],
                item["question"]
            )

            for item in dataset

        }

        if key in existing:

            continue

        ok = add_question(

            dataset=dataset,

            category=category,

            reasoning_type=config[
                "reasoning_type"
            ],

            difficulty=config[
                "difficulty"
            ],

            question=question,

            node=node,

            baseline_modes=config[
                "baseline_modes"
            ]

        )

        if ok:

            added += 1

    return added


# ---------------------------------------------------------
# Load knowledge graph
# ---------------------------------------------------------

with open(

    INPUT_FILE,

    encoding="utf-8"

) as file:

    graph = json.load(
        file
    )


nodes = list(
    graph.values()
)


dataset = []


print("=" * 60)

print(
    f"Knowledge graph nodes : {len(nodes)}"
)

print("=" * 60)


# ---------------------------------------------------------
# Generate categories
# ---------------------------------------------------------

category_counts = {}


for category, target in CATEGORY_TARGETS.items():

    before = len(dataset)

    added = add_category_questions(

        dataset=dataset,

        nodes=nodes,

        category=category,

        target=target

    )

    after = len(dataset)

    category_counts[
        category
    ] = after - before


# ---------------------------------------------------------
# Remove duplicate questions
# ---------------------------------------------------------

dataset = remove_duplicates(
    dataset
)


# ---------------------------------------------------------
# Category-aware recovery
#
# If duplicate removal caused a category to fall below
# its target, try to refill that category from the remaining
# candidate pool.
# ---------------------------------------------------------

for category, target in CATEGORY_TARGETS.items():

    current = sum(

        1

        for item in dataset

        if item["category"] == category

    )

    missing = target - current

    if missing <= 0:

        continue

    pool = build_candidate_pool(
        nodes,
        category
    )

    existing = {

        question_key(
            item["category"],
            item["question"]
        )

        for item in dataset

    }

    config = CATEGORY_CONFIG[
        category
    ]

    for question, node in pool:

        if missing <= 0:

            break

        key = question_key(
            category,
            question
        )

        if key in existing:

            continue

        ok = add_question(

            dataset=dataset,

            category=category,

            reasoning_type=config[
                "reasoning_type"
            ],

            difficulty=config[
                "difficulty"
            ],

            question=question,

            node=node,

            baseline_modes=config[
                "baseline_modes"
            ]

        )

        if not ok:

            continue

        existing.add(
            key
        )

        missing -= 1


# ---------------------------------------------------------
# Final duplicate removal
# ---------------------------------------------------------

dataset = remove_duplicates(
    dataset
)


# ---------------------------------------------------------
# Keep exactly the configured total
# ---------------------------------------------------------

expected = TOTAL_QUESTIONS


if len(dataset) > expected:

    # Prefer preserving category targets rather than
    # truncating randomly.
    selected = []

    for category, target in CATEGORY_TARGETS.items():

        category_items = [

            item

            for item in dataset

            if item["category"] == category

        ]

        selected.extend(
            category_items[:target]
        )

    dataset = selected


# ---------------------------------------------------------
# Final shuffle
# ---------------------------------------------------------

random.shuffle(
    dataset
)


# ---------------------------------------------------------
# Save benchmark
# ---------------------------------------------------------

OUTPUT_FILE.parent.mkdir(

    parents=True,

    exist_ok=True

)


with open(

    OUTPUT_FILE,

    "w",

    encoding="utf-8"

) as file:

    json.dump(

        dataset,

        file,

        indent=4,

        ensure_ascii=False

    )


# ---------------------------------------------------------
# Statistics
# ---------------------------------------------------------

print("=" * 60)

print(
    "Industrial benchmark generated successfully"
)

print(
    f"Total questions : {len(dataset)}"
)

print(
    f"Output          : {OUTPUT_FILE}"
)

print("=" * 60)


# ---------------------------------------------------------
# Category statistics
# ---------------------------------------------------------

categories = {}


for item in dataset:

    category = item[
        "category"
    ]

    categories[
        category
    ] = (

        categories.get(
            category,
            0
        )

        + 1

    )


print()

print(
    "Questions by category"
)


for category in CATEGORY_TARGETS:

    print(

        f"{category:15s}: "
        f"{categories.get(category, 0)} "
        f"/ {CATEGORY_TARGETS[category]}"

    )


# ---------------------------------------------------------
# Difficulty statistics
# ---------------------------------------------------------

difficulties = {}


for item in dataset:

    difficulty = item[
        "difficulty"
    ]

    difficulties[
        difficulty
    ] = (

        difficulties.get(
            difficulty,
            0
        )

        + 1

    )


print()

print(
    "Questions by difficulty"
)


for difficulty in sorted(
    difficulties
):

    print(

        f"{difficulty:15s}: "
        f"{difficulties[difficulty]}"

    )


# ---------------------------------------------------------
# Final summary
# ---------------------------------------------------------

print()

print(
    "Knowledge graph nodes :",
    len(nodes)
)

print(
    "Generated questions   :",
    len(dataset)
)

print(
    "Expected questions    :",
    TOTAL_QUESTIONS
)


# ---------------------------------------------------------
# Integrity checks
# ---------------------------------------------------------

actual_counts = {

    category: sum(

        1

        for item in dataset

        if item["category"] == category

    )

    for category in CATEGORY_TARGETS

}


missing_categories = {

    category: (

        CATEGORY_TARGETS[category]
        - actual_counts.get(
            category,
            0
        )

    )

    for category in CATEGORY_TARGETS

    if actual_counts.get(
        category,
        0
    ) < CATEGORY_TARGETS[category]

}


if missing_categories:

    print()

    print(
        "WARNING"
    )

    print(
        "Some category targets could not "
        "be filled from the available "
        "knowledge-graph evidence:"
    )

    for category, missing in (
        missing_categories.items()
    ):

        print(

            f"  {category}: "
            f"{missing} missing"

        )


if len(dataset) != TOTAL_QUESTIONS:

    print()

    print(
        "WARNING"
    )

    print(

        f"Expected {TOTAL_QUESTIONS} "
        f"questions but generated "
        f"{len(dataset)}."

    )

else:

    print()

    print(
        "Dataset target reached successfully."
    )


print("=" * 60)

