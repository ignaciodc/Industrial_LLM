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

TOTAL_QUESTIONS = sum(CATEGORY_TARGETS.values())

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

    return " ".join(str(text).split())


def first_sentence(text):

    text = clean(text)

    if not text:

        return ""

    for separator in [".", "\n", ";"]:

        if separator in text:

            return text.split(separator)[0].strip()

    return text


def has_text(node, field):

    value = clean(node.get(field, ""))

    return bool(value)


# ---------------------------------------------------------
# Reference answer
# ---------------------------------------------------------

def build_reference_answer(node, question, category):
    """
    Build the reference answer from the field that actually
    corresponds to the generated question.

    This is intentionally question-driven rather than category-driven.
    A single benchmark category can contain questions about inputs,
    outputs, validation, interpretation, pitfalls, or workflow.
    """

    question_clean = clean(question).lower()

    # ---------------------------------------------------------
    # Workflow / NEXT questions
    # ---------------------------------------------------------

    if any(
        phrase in question_clean
        for phrase in [
            "after completing",
            "after using",
            "recommended next",
            "recommended after",
            "which tool is recommended after",
            "which analysis normally follows",
            "what should be done next",
            "next analytical step",
        ]
    ):
        value = clean(node.get("next_text", ""))

        if value:
            return value

        next_tools = node.get("next_tools", [])

        if next_tools:
            return clean(", ".join(str(x) for x in next_tools))

    # ---------------------------------------------------------
    # INPUT questions
    # ---------------------------------------------------------

    if (
        "what inputs" in question_clean
        or "what data is needed" in question_clean
        or "inputs are required" in question_clean
    ):
        value = clean(node.get("inputs", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # OUTPUT questions
    # ---------------------------------------------------------

    if (
        "what outputs" in question_clean
        or "what information" in question_clean
        or "what does" in question_clean
        and "provide" in question_clean
    ):
        value = clean(node.get("output", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # VALIDATION questions
    # ---------------------------------------------------------

    if (
        "validated" in question_clean
        or "validation procedure" in question_clean
        or "verify that" in question_clean
        or "reliable results" in question_clean
    ):
        value = clean(node.get("validation", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # INTERPRETATION questions
    # ---------------------------------------------------------

    if (
        "interpreted" in question_clean
        or "correct interpretation" in question_clean
        or "what conclusions" in question_clean
    ):
        value = clean(node.get("interpretation", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # PITFALL questions
    # ---------------------------------------------------------

    if (
        "mistakes" in question_clean
        or "incorrect conclusions" in question_clean
        or "pitfalls" in question_clean
    ):
        value = clean(node.get("pitfalls", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # WHEN-TO-USE questions
    # ---------------------------------------------------------

    if (
        "when should" in question_clean
        or "analytical scenario" in question_clean
        or "recommended" in question_clean
        and "scenario" in question_clean
    ):
        value = clean(node.get("when_to_use", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # EXAMPLES
    # ---------------------------------------------------------

    if (
        "give an example" in question_clean
        or "typically used" in question_clean
    ):
        value = clean(node.get("examples", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # PREREQUISITES
    # ---------------------------------------------------------

    if (
        "prerequisites" in question_clean
        or "what should be checked before" in question_clean
        or "before running" in question_clean
    ):
        value = clean(node.get("prereqs", ""))

        if value:
            return value

    # ---------------------------------------------------------
    # Conservative fallback
    # ---------------------------------------------------------

    fallback = [
        "output",
        "inputs",
        "validation",
        "interpretation",
        "pitfalls",
        "next_text",
        "when_to_use",
        "examples",
        "prereqs",
    ]

    for field in fallback:

        value = clean(node.get(field, ""))

        if value:
            return value

    return clean(node.get("text", ""))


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

    dataset.append({

        "id": f"{category[:3].upper()}_{len(dataset)+1:03d}",

        "category": category,

        "reasoning_type": reasoning_type,

        "difficulty": difficulty,

        "question": question,

        "machine": machine if requires_machine else None,

        "requires_machine": requires_machine,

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

            "reference_answer": build_reference_answer(
                node,
                question,
                category
            )

        }

    })

def add_candidate_questions(
    dataset,
    candidates,
    target,
    category,
    reasoning_type,
    difficulty,
    node,
    baseline_modes
):
    """
    Add up to `target` distinct candidate questions for one node.
    Questions are selected deterministically from the available
    candidates after shuffling.
    """

    if not candidates:
        return 0

    unique = list(dict.fromkeys(
        q.strip()
        for q in candidates
        if q and q.strip()
    ))

    random.shuffle(unique)

    added = 0

    for question in unique[:target]:

        add_question(
            dataset=dataset,
            category=category,
            reasoning_type=reasoning_type,
            difficulty=difficulty,
            question=question,
            node=node,
            baseline_modes=baseline_modes
        )

        added += 1

    return added


# ---------------------------------------------------------
# Node selection
# ---------------------------------------------------------

def sample(nodes, condition):

    return [

        node

        for node in nodes

        if condition(node)

    ]


def balanced_sample(nodes, amount):

    if not nodes or amount <= 0:
        return []

    if len(nodes) >= amount:
        return random.sample(nodes, amount)

    result = []

    shuffled = nodes[:]

    while len(result) < amount:
        random.shuffle(shuffled)
        result.extend(shuffled)

    return result[:amount]


# ---------------------------------------------------------
# Duplicate detection
# ---------------------------------------------------------

def remove_duplicates(dataset):

    seen = set()

    result = []

    for question in dataset:

        key = (

            question["category"],

            question["question"]

        )

        if key in seen:

            continue

        seen.add(key)

        result.append(question)

    return result


# ---------------------------------------------------------
# Load knowledge graph
# ---------------------------------------------------------

with open(

    INPUT_FILE,

    encoding="utf-8"

) as file:

    graph = json.load(file)

nodes = list(graph.values())

dataset = []

print("=" * 60)
print(f"Knowledge graph nodes : {len(nodes)}")
print("=" * 60)

# ---------------------------------------------------------
# Manual questions
# ---------------------------------------------------------

manual_nodes = balanced_sample(
    nodes,
    CATEGORY_TARGETS["manual"]
)

for node in manual_nodes:

    candidates = []

    if has_text(node, "when_to_use"):

        candidates.append(
            f"When should {node['tool']} be used?"
        )

    if has_text(node, "prereqs"):

        candidates.append(
            f"What prerequisites should be verified before using {node['tool']}?"
        )

    if has_text(node, "output"):

        candidates.append(
            f"What information does {node['tool']} provide?"
        )

    if has_text(node, "pitfalls"):

        candidates.append(
            f"What mistakes should be avoided when using {node['tool']}?"
        )

    if has_text(node, "examples"):

        candidates.append(
            f"Give an example of when {node['tool']} should be applied."
        )

    if not candidates:

        candidates.append(
            f"What is {node['tool']}?"
        )

    add_question(

        dataset=dataset,

        category="manual",

        reasoning_type="lookup",

        difficulty="easy",

        question=random.choice(candidates),

        node=node,

        baseline_modes=[
            "LLM"
        ]

    )

    # ---------------------------------------------------------
# Database questions
# ---------------------------------------------------------

database_nodes = balanced_sample(

    sample(

        nodes,

        lambda n:

            has_text(n, "inputs")

            or has_text(n, "prereqs")

            or has_text(n, "validation")

            or has_text(n, "output")

    ),

    CATEGORY_TARGETS["database"]

)

for node in database_nodes:

    candidates = []

    if has_text(node, "inputs"):

        candidates.append(

            f"What inputs are required for {node['tool']}?"

        )

    if has_text(node, "prereqs"):

        candidates.append(

            f"What should be checked before running {node['tool']}?"

        )

    if has_text(node, "validation"):

        candidates.append(

            f"How can the results of {node['tool']} be validated?"

        )

    if has_text(node, "output"):

        candidates.append(

            f"What outputs are expected from {node['tool']}?"

        )

    if not candidates:

        candidates.append(

            f"What data is needed for {node['tool']}?"

        )

    add_question(

        dataset=dataset,

        category="database",

        reasoning_type="lookup",

        difficulty="easy",

        question=random.choice(candidates),

        node=node,

        baseline_modes=[

            "LLM"

        ]

    )


# ---------------------------------------------------------
# Analytics questions
# ---------------------------------------------------------

analytics_nodes = balanced_sample(

    sample(

        nodes,

        lambda n:

            has_text(n, "interpretation")

            or has_text(n, "pitfalls")

            or has_text(n, "validation")

            or has_text(n, "examples")

            or has_text(n, "when_to_use")

    ),

    CATEGORY_TARGETS["analytics"]

)

for node in analytics_nodes:

    candidates = []

    if has_text(node, "interpretation"):

        candidates.append(

            f"How should the results of {node['tool']} be interpreted?"

        )

    if has_text(node, "pitfalls"):

        candidates.append(

            f"What common mistakes lead to incorrect conclusions when using {node['tool']}?"

        )

    if has_text(node, "validation"):

        candidates.append(

            f"How can you verify that the analysis produced by {node['tool']} is correct?"

        )

    if has_text(node, "examples"):

        candidates.append(

            f"According to the handbook, how is {node['tool']} typically used?"

        )

    if has_text(node, "when_to_use"):

        candidates.append(

            f"In which analytical scenario is {node['tool']} recommended?"

        )

    if not candidates:

        candidates.append(

            f"Explain the purpose of {node['tool']}."

        )

    add_question(

        dataset=dataset,

        category="analytics",

        reasoning_type="analytical",

        difficulty="medium",

        question=random.choice(candidates),

        node=node,

        baseline_modes=[

            "LLM",

            "RAG"

        ]

    )

    # ---------------------------------------------------------
# Hybrid reasoning
# ---------------------------------------------------------

hybrid_nodes = balanced_sample(

    sample(

        nodes,

        lambda n:

            has_text(n, "next_text")

            or len(n.get("next_tools", [])) > 0

    ),

    CATEGORY_TARGETS["hybrid"]

)

for node in hybrid_nodes:

    candidates = []

    if has_text(node, "next_text"):

        candidates.append(

            (
                f"After completing {node['tool']}, "
                "what should be done next?"
            )

        )

        candidates.append(

            (
                f"What is the recommended next analytical step "
                f"after using {node['tool']}?"
            )

        )

    if node.get("next_tools"):

        candidates.append(

            (
                f"Which tool is recommended after "
                f"{node['tool']}?"
            )

        )

    if has_text(node, "when_to_use"):

        candidates.append(

            (
                f"Which analysis normally follows "
                f"{node['tool']} in a complete workflow?"
            )

        )

    if not candidates:

        continue

    add_question(

        dataset=dataset,

        category="hybrid",

        reasoning_type="multi_step",

        difficulty="hard",

        question=random.choice(candidates),

        node=node,

        baseline_modes=[

            "RAG",

            "PROPOSED"

        ]

    )

# ---------------------------------------------------------
# Robustness questions
# ---------------------------------------------------------

robustness_nodes = balanced_sample(
    sample(
        nodes,
        lambda n:
            has_text(n, "pitfalls")
            or has_text(n, "validation")
            or has_text(n, "prereqs")
            or has_text(n, "when_to_use")
    ),
    CATEGORY_TARGETS["robustness"]
)

for node in robustness_nodes:

    candidates = []

    if has_text(node, "pitfalls"):

        candidates.append(
            f"What could cause misleading results when using {node['tool']}?"
        )

    if has_text(node, "validation"):

        candidates.append(
            f"How can the robustness of {node['tool']} results be checked?"
        )

    if has_text(node, "prereqs"):

        candidates.append(
            f"What should be checked to ensure {node['tool']} is used correctly?"
        )

    if has_text(node, "when_to_use"):

        candidates.append(
            f"When should {node['tool']} be used to avoid inappropriate analysis?"
        )

    if not candidates:

        continue

    add_question(
        dataset=dataset,
        category="robustness",
        reasoning_type="robustness",
        difficulty="hard",
        question=random.choice(candidates),
        node=node,
        baseline_modes=[
            "LLM",
            "RAG",
            "PROPOSED"
        ]
    )


# ---------------------------------------------------------
# Interpretation questions
# ---------------------------------------------------------

interpretation_nodes = balanced_sample(

    sample(

        nodes,

        lambda n:

            has_text(n, "interpretation")

    ),

    CATEGORY_TARGETS["interpretation"]

)

for node in interpretation_nodes:

    candidates = [

        (

            f"How should the results produced by "

            f"{node['tool']} be interpreted?"

        ),

        (

            f"What is the correct interpretation "

            f"of the output of {node['tool']}?"

        ),

        (

            f"What conclusions can be drawn "

            f"from {node['tool']}?"

        )

    ]

    add_question(

        dataset=dataset,

        category="interpretation",

        reasoning_type="interpretation",

        difficulty="medium",

        question=random.choice(candidates),

        node=node,

        baseline_modes=[

            "LLM",

            "RAG"

        ]

    )


# ---------------------------------------------------------
# Validation questions
# ---------------------------------------------------------

validation_nodes = balanced_sample(

    sample(

        nodes,

        lambda n:

            has_text(n, "validation")

    ),

    CATEGORY_TARGETS["validation"]

)

for node in validation_nodes:

    candidates = [

        (

            f"How can the results obtained with "

            f"{node['tool']} be validated?"

        ),

        (

            f"What validation procedure is "

            f"recommended for {node['tool']}?"

        ),

        (

            f"How do you know whether "

            f"{node['tool']} has produced reliable results?"

        )

    ]

    add_question(

        dataset=dataset,

        category="validation",

        reasoning_type="validation",

        difficulty="medium",

        question=random.choice(candidates),

        node=node,

        baseline_modes=[

            "LLM",

            "RAG",

            "PROPOSED"

        ]

    )
# ---------------------------------------------------------
# Fill remaining category targets with unused candidate
# questions from nodes that contain enough handbook evidence.
# ---------------------------------------------------------

def existing_questions(dataset, category):

    return {
        q["question"].strip().lower()
        for q in dataset
        if q["category"] == category
    }


def add_extra_questions(
    category,
    target,
    candidates_by_node,
    reasoning_type,
    difficulty,
    baseline_modes
):

    current = sum(
        1
        for q in dataset
        if q["category"] == category
    )

    missing = target - current

    if missing <= 0:
        return

    existing = existing_questions(
        dataset,
        category
    )

    possible = []

    for node, candidates in candidates_by_node:

        for question in candidates:

            question = question.strip()

            if not question:
                continue

            if question.lower() in existing:
                continue

            possible.append(
                (question, node)
            )

    random.shuffle(possible)

    added = 0

    for question, node in possible:

        if added >= missing:
            break

        if question.lower() in existing:
            continue

        add_question(
            dataset=dataset,
            category=category,
            reasoning_type=reasoning_type,
            difficulty=difficulty,
            question=question,
            node=node,
            baseline_modes=baseline_modes
        )

        existing.add(question.lower())

        added += 1

    # ---------------------------------------------------------
# Final cleanup
# ---------------------------------------------------------

dataset = remove_duplicates(dataset)

random.shuffle(dataset)

expected = TOTAL_QUESTIONS

if len(dataset) > expected:

    dataset = dataset[:expected]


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

print("Industrial benchmark generated successfully")

print(f"Total questions : {len(dataset)}")

print(f"Output          : {OUTPUT_FILE}")

print("=" * 60)


# ----------------------------
# Category statistics
# ----------------------------

categories = {}

for sample in dataset:

    categories[sample["category"]] = (

        categories.get(sample["category"], 0)

        + 1

    )

print()

print("Questions by category")

for category in sorted(categories):

    print(

        f"{category:15s}: {categories[category]}"

    )


# ----------------------------
# Difficulty statistics
# ----------------------------

difficulties = {}

for sample in dataset:

    difficulties[sample["difficulty"]] = (

        difficulties.get(sample["difficulty"], 0)

        + 1

    )

print()

print("Questions by difficulty")

for difficulty in sorted(difficulties):

    print(

        f"{difficulty:15s}: {difficulties[difficulty]}"

    )


# ----------------------------
# Final summary
# ----------------------------

print()

print("Knowledge graph nodes :", len(nodes))

print("Generated questions   :", len(dataset))

print("Expected questions    :", TOTAL_QUESTIONS)

if len(dataset) != TOTAL_QUESTIONS:

    print()

    print("WARNING")

    print(

        f"Expected {TOTAL_QUESTIONS} questions "

        f"but generated {len(dataset)}."

    )

print("=" * 60)