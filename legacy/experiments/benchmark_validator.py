
"""
benchmark_validator.py

Benchmark validator.

Input:
    experiments/results/results.csv

Output:
    experiments/results/validated_results.csv

The validator produces:
    - semantic_similarity
    - keyword_coverage
    - combined_score
    - matched_keywords
    - validation
    - validation_type
    - expected_answer
    - essential_keyword_coverage
    - essential_matched_keywords
    - concept_match
    - entity_match
"""

import csv
import re
import unicodedata
from pathlib import Path

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim


INPUT_FILE = Path("experiments/results/results.csv")
OUTPUT_FILE = Path("experiments/results/validated_results.csv")


# =========================================================
# Semantic model
# =========================================================

print("Loading semantic similarity model...")
model = SentenceTransformer("all-MiniLM-L6-v2")


# =========================================================
# Stopwords
# =========================================================

STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "for",
    "is", "are", "in", "on", "with", "by", "be", "this",
    "that", "it", "as", "at", "from", "what", "how",
    "which", "when", "where", "why", "does", "do",
    "should", "normally", "typically", "according",
    "handbook", "used", "use", "using", "following",
    "complete", "workflow", "analysis", "analytical",
    "function", "module", "output", "outputs", "input",
    "inputs", "required", "expected", "recommended",
    "purpose", "scenario", "scenarios", "before",
    "after", "running", "run", "results", "result",
    "answer", "see", "rid", "tool", "topic", "intents",
    "according", "generally", "typically"
}


# =========================================================
# Unicode / cleaning
# =========================================================

def normalize_unicode(text):
    text = str(text or "")

    replacements = {
        "â€¢": "•",
        "â€“": "-",
        "â€”": "-",
        "â†’": "->",
        "â€œ": '"',
        "â€": '"',
        "â€˜": "'",
        "â€™": "'",
    }

    for bad, good in replacements.items():
        text = text.replace(bad, good)

    return unicodedata.normalize(
        "NFKC",
        text
    )


def clean(text):
    text = normalize_unicode(text)

    text = text.lower()

    # Remove RID metadata.
    text = re.sub(
        r"\brid\s*[:=]\s*[a-z0-9_.-]+",
        " ",
        text
    )

    # Remove common wrappers.
    text = re.sub(
        r"\b(answer|output|response|result)\s*:\s*",
        " ",
        text
    )

    # Canonical technical names.
    replacements = {
        "oee components": "oeecomponents",
        "change over analysis": "changeoveranalysis",
        "change-over analysis": "changeoveranalysis",
        "serial search": "serialsearch",
        "quality analysis": "qualityanalysis",
        "ctt analysis": "cttanalysis",
        "auto random forest": "auto_random_forest",
        "auto-random-forest": "auto_random_forest",
        "xg boost": "xgboost",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Normalise bullets without deleting their information.
    text = text.replace("•", " ")
    text = text.replace("→", " ")
    text = text.replace("->", " ")

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


# =========================================================
# Technical entities
# =========================================================

TOOL_ALIASES = {
    "oeecomponents": {
        "oeecomponents",
        "oee components",
    },
    "changeoveranalysis": {
        "changeoveranalysis",
        "change over analysis",
        "change-over analysis",
    },
    "qualityanalysis": {
        "qualityanalysis",
        "quality analysis",
    },
    "serialsearch": {
        "serialsearch",
        "serial search",
    },
    "cttanalysis": {
        "cttanalysis",
        "ctt analysis",
        "ctt",
    },
    "auto_random_forest": {
        "auto_random_forest",
        "auto random forest",
        "auto-random-forest",
        "autorandomforest",
    },
    "xgboost": {
        "xgboost",
        "xg boost",
    },
    "global": {
        "global",
    },
    "ai_spc": {
        "ai_spc",
        "ai spc",
        "ai-spc",
    },
    "base_analytics": {
        "base_analytics",
        "base analytics",
    },
    "advanced_analytics": {
        "advanced_analytics",
        "advanced analytics",
    },
    "wormhole": {
        "wormhole",
        "worm hole",
    },
}


def canonical_tools(text):
    """
    Return canonical technical entities mentioned in text.
    """

    normalized = clean(text)

    found = set()

    for canonical, aliases in TOOL_ALIASES.items():

        for alias in aliases:

            if clean(alias) in normalized:
                found.add(canonical)
                break

    return found


# =========================================================
# Keywords
# =========================================================

def keywords(text):
    text = clean(text)

    tokens = re.findall(
        r"[a-z0-9_+.%-]+",
        text
    )

    result = set()

    for token in tokens:

        if len(token) <= 2:
            continue

        if token in STOPWORDS:
            continue

        result.add(token)

    return result


def keyword_overlap(reference, answer):

    reference_keywords = keywords(reference)

    if not reference_keywords:
        return 0.0, []

    answer_keywords = keywords(answer)

    matched = sorted(
        reference_keywords & answer_keywords
    )

    coverage = (
        len(matched)
        / len(reference_keywords)
    )

    return coverage, matched


# =========================================================
# Essential overlap
# =========================================================

def essential_overlap(reference, answer):

    reference_tokens = keywords(reference)

    if not reference_tokens:
        return 0.0, []

    answer_tokens = keywords(answer)

    matched = sorted(
        reference_tokens & answer_tokens
    )

    coverage = (
        len(matched)
        / len(reference_tokens)
    )

    return coverage, matched


# =========================================================
# Semantic similarity
# =========================================================

def semantic_similarity(reference, answer):

    if not reference or not answer:
        return 0.0

    e1 = model.encode(
        reference,
        convert_to_tensor=True
    )

    e2 = model.encode(
        answer,
        convert_to_tensor=True
    )

    value = float(
        cos_sim(e1, e2).item()
    )

    # Defensive clamp.
    return max(
        0.0,
        min(
            1.0,
            value
        )
    )


# =========================================================
# Question type
# =========================================================

def question_type(question):

    q = clean(question)

    if any(
        marker in q
        for marker in [
            "what inputs",
            "which inputs",
            "inputs are required",
            "inputs required",
            "input required",
            "what should be checked before",
            "checked before",
            "prerequisites",
        ]
    ):
        return "input"

    if any(
        marker in q
        for marker in [
            "what outputs",
            "which outputs",
            "outputs are expected",
            "output expected",
        ]
    ):
        return "output"

    if any(
        marker in q
        for marker in [
            "after ",
            "next ",
            "follows ",
            "following ",
            "recommended after",
            "recommended next",
            "what should be done next",
            "what comes next",
        ]
    ):
        return "workflow"

    if any(
        marker in q
        for marker in [
            "how do you know",
            "how can",
            "validated",
            "validation",
            "reliable results",
            "reliable result",
            "reliable",
            "what pitfalls",
            "what mistakes",
            "mistakes should be avoided",
        ]
    ):
        return "validation"

    return "generic"


# =========================================================
# Expected answer extraction
# =========================================================

def extract_expected_answer(reference, question):

   
    """
    For benchmark validation we compare against the complete
    reference answer.

    Cleaning is limited to the normal text normalization
    performed by clean().
    """

    if not reference:
        return ""

    return clean(reference)
'''
    if not reference:
        return ""

    text = normalize_unicode(reference)

    # -----------------------------------------------------
    # IMPORTANT:
    #
    # Do not aggressively delete handbook content.
    # Some reference answers contain useful information
    # after metadata fields.
    # -----------------------------------------------------

    # Remove RID.
    text = re.sub(
        r"\bRID\s*:\s*[A-Za-z0-9_.-]+",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove TOOL identifiers but preserve surrounding text.
    text = re.sub(
        r"\bTOOL\s*:\s*[A-Za-z0-9_.-]+",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove TOPIC field.
    text = re.sub(
        r"\bTOPIC\s*:\s*.*?(?=\bINTENTS\s*:|\bMETRICS\s*:|\||$)",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove INTENTS field.
    text = re.sub(
        r"\bINTENTS\s*:\s*.*?(?=\bMETRICS\s*:|\bBOTTLENECK\s+IDENTIFICATION\s*:|\bOPTIMIZATION\s+SEQUENCE\s*:|\||$)",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove METRICS metadata.
    text = re.sub(
        r"\bMETRICS\s*:\s*.*?(?=\bBOTTLENECK\s+IDENTIFICATION\s*:|\bOPTIMIZATION\s+SEQUENCE\s*:|\||$)",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove bottleneck metadata.
    text = re.sub(
        r"\bBOTTLENECK\s+IDENTIFICATION\s*:\s*.*?(?=\bOPTIMIZATION\s+SEQUENCE\s*:|\||$)",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove optimization metadata.
    text = re.sub(
        r"\bOPTIMIZATION\s+SEQUENCE\s*:\s*.*?(?=\||$)",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Clean separators.
    text = re.sub(
        r"\s*\|\s*",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    text = re.sub(
        r"^[\s|:;,-]+",
        "",
        text
    ).strip()

    return clean(text)

'''
# =========================================================
# Reference items
# =========================================================

def split_reference_items(reference):

    reference = normalize_unicode(reference)

    # Bullet list.
    parts = re.split(
        r"\s*•\s*",
        reference
    )

    parts = [
        clean(x)
        for x in parts
        if clean(x)
    ]

    if len(parts) > 1:
        return parts

    # Dash list.
    parts = re.split(
        r"\s+-\s+",
        reference
    )

    parts = [
        clean(x)
        for x in parts
        if clean(x)
    ]

    if len(parts) > 1:
        return parts

    # Numbered list.
    parts = re.split(
        r"\s*(?:\d+[\.)])\s+",
        reference
    )

    parts = [
        clean(x)
        for x in parts
        if clean(x)
    ]

    if len(parts) > 1:
        return parts

    return [
        clean(reference)
    ] if clean(reference) else []


# =========================================================
# Availability / echo
# =========================================================

def contains_unavailable(answer):

    text = clean(answer)

    patterns = [
        "information unavailable",
        "not available",
        "cannot determine",
        "unable to determine",
        "no information",
        "not provided",
        "insufficient information",
        "unknown",
    ]

    return any(
        pattern in text
        for pattern in patterns
    )


def contains_question_echo(question, answer):

    q = clean(question)
    a = clean(answer)

    if not q or not a:
        return False

    return q in a


# =========================================================
# Concept / entity helpers
# =========================================================

def concept_match(reference, answer):

    reference_keywords = keywords(reference)

    if not reference_keywords:
        return False

    answer_keywords = keywords(answer)

    overlap = (
        len(
            reference_keywords
            & answer_keywords
        )
        / len(reference_keywords)
    )

    return overlap >= 0.25


# =========================================================
# Workflow validation
# =========================================================

def validate_workflow(
    expected,
    answer,
    sem,
    kw
):

    if not answer:
        return "incorrect"

    if contains_unavailable(answer):
        return "incorrect"

    reference_items = split_reference_items(
        expected
    )

    if not reference_items:
        return "incorrect"

    answer_tools = canonical_tools(
        answer
    )

    covered = 0

    for item in reference_items:

        item_tools = canonical_tools(
            item
        )

        item_kw, _ = keyword_overlap(
            item,
            answer
        )

        item_sem = semantic_similarity(
            item,
            answer
        )

        # -------------------------------------------------
        # Technical entity evidence.
        # -------------------------------------------------

        tool_match = bool(
            item_tools
            & answer_tools
        )

        # -------------------------------------------------
        # Branch coverage.
        #
        # Entity + some context is strong evidence.
        # -------------------------------------------------

        if tool_match and (
            item_kw >= 0.15
            or item_sem >= 0.40
        ):
            covered += 1
            continue

        # Strong textual match.
        if (
            item_sem >= 0.68
            and item_kw >= 0.25
        ):
            covered += 1
            continue

        # For a single short expected item,
        # an exact technical entity is enough.
        if (
            len(reference_items) == 1
            and tool_match
        ):
            covered += 1
            continue

    coverage = (
        covered / len(reference_items)
    )

    # -----------------------------------------------------
    # Single expected workflow item.
    # -----------------------------------------------------

    if len(reference_items) == 1:

        if coverage == 1.0:
            return "correct"

        if (
            sem >= 0.45
            or kw >= 0.20
        ):
            return "partial"

        return "incorrect"

    # -----------------------------------------------------
    # Multiple workflow branches.
    # -----------------------------------------------------

    if coverage >= 0.80:
        return "correct"

    if coverage >= 0.30:
        return "partial"

    return "incorrect"


# =========================================================
# Factual validation
# =========================================================

def validate_factual(
    expected,
    answer,
    sem,
    kw
):

    if not answer:
        return "incorrect"

    if contains_unavailable(answer):
        return "incorrect"

    expected_tools = canonical_tools(
        expected
    )

    answer_tools = canonical_tools(
        answer
    )

    # If the reference contains a specific tool/entity,
    # its absence is meaningful evidence against correctness.
    if expected_tools:

        if not (
            expected_tools
            & answer_tools
        ):
            return "incorrect"

    # Strong semantic + lexical agreement.
    if (
        sem >= 0.78
        and kw >= 0.30
    ):
        return "correct"

    # Strong semantic agreement with short references.
    if (
        sem >= 0.88
        and kw >= 0.15
    ):
        return "correct"

    # Partial evidence.
    if (
        sem >= 0.55
        and kw >= 0.15
    ):
        return "partial"

    if (
        kw >= 0.30
        or sem >= 0.65
    ):
        return "partial"

    return "incorrect"


# =========================================================
# Validation-question validation
# =========================================================

def validate_validation(
    expected,
    answer,
    sem,
    kw
):

    if not answer:
        return "incorrect"

    if contains_unavailable(answer):
        return "incorrect"

    expected_tools = canonical_tools(
        expected
    )

    answer_tools = canonical_tools(
        answer
    )

    # Technical entity explicitly required.
    if expected_tools:

        if not (
            expected_tools
            & answer_tools
        ):
            # Do not automatically reject if there is
            # strong semantic evidence.
            if sem < 0.75:
                return "incorrect"

    if (
        sem >= 0.75
        and kw >= 0.25
    ):
        return "correct"

    if (
        sem >= 0.55
        and kw >= 0.15
    ):
        return "partial"

    if (
        kw >= 0.30
        or sem >= 0.65
    ):
        return "partial"

    return "incorrect"


# =========================================================
# Generic validation
# =========================================================

def validate_generic(
    reference,
    answer,
    sem,
    kw
):

    if not answer:
        return "incorrect"

    if contains_unavailable(answer):
        return "incorrect"

    expected_tools = canonical_tools(reference)
    answer_tools = canonical_tools(answer)

    entity_match = bool(
        expected_tools & answer_tools
    )

    # ----------------------------------
    # Correct
    # ----------------------------------

    if (
        sem >= 0.70
        and kw >= 0.25
    ):
        return "correct"

    if (
        entity_match
        and sem >= 0.50
    ):
        return "correct"

    # ----------------------------------
    # Partial
    # ----------------------------------

    if (
        sem >= 0.45
        or kw >= 0.15
        or entity_match
    ):
        return "partial"

    return "incorrect"


# =========================================================
# Row validation
# =========================================================

def validate_row(row):

    reference = row.get(
        "reference_answer",
        ""
    )

    answer = row.get(
        "answer",
        ""
    )

    question = row.get(
        "question",
        ""
    )

    # -----------------------------------------------------
    # Expected answer
    # -----------------------------------------------------

    expected = extract_expected_answer(
        reference,
        question
    )

    # -----------------------------------------------------
    # Semantic similarity
    # -----------------------------------------------------

    sem = semantic_similarity(
        expected,
        answer
    )

    # -----------------------------------------------------
    # Keyword coverage
    # -----------------------------------------------------

    kw, matched = keyword_overlap(
        expected,
        answer
    )

    # -----------------------------------------------------
    # Essential coverage
    #
    # For the final benchmark we deliberately use the same
    # substantive keyword basis. This avoids introducing a
    # second fragile classifier just for audit columns.
    # -----------------------------------------------------

    essential_kw, essential_matched = essential_overlap(
        expected,
        answer
    )

    # -----------------------------------------------------
    # Technical entities
    # -----------------------------------------------------

    expected_entities = canonical_tools(
        expected
    )

    answer_entities = canonical_tools(
        answer
    )

    entity_match = bool(
        expected_entities
        & answer_entities
    )

    # -----------------------------------------------------
    # Concept match
    # -----------------------------------------------------

    has_concept_match = concept_match(
        expected,
        answer
    )

    # -----------------------------------------------------
    # Combined score
    # -----------------------------------------------------

    score = (
        0.6 * sem
        + 0.4 * kw
    )

    # -----------------------------------------------------
    # Determine question type
    # -----------------------------------------------------

    validation_type = question_type(
        question
    )

    # -----------------------------------------------------
    # Basic failure guards
    # -----------------------------------------------------

    if not answer or contains_unavailable(answer):

        label = "incorrect"

    elif contains_question_echo(
        question,
        answer
    ):

        label = "incorrect"

    # -----------------------------------------------------
    # Specialized validation
    # -----------------------------------------------------

    elif validation_type == "workflow":

        label = validate_workflow(
            expected,
            answer,
            sem,
            kw
        )

    elif validation_type in (
        "input",
        "output",
    ):

        label = validate_factual(
            expected,
            answer,
            sem,
            kw
        )

    elif validation_type == "validation":

        label = validate_validation(
            expected,
            answer,
            sem,
            kw
        )

    else:

        label = validate_generic(
            expected,
            answer,
            sem,
            kw
        )

    # -----------------------------------------------------
    # Store metrics
    # -----------------------------------------------------

    row["semantic_similarity"] = round(
        sem,
        3
    )

    row["keyword_coverage"] = round(
        kw,
        3
    )

    row["combined_score"] = round(
        score,
        3
    )

    row["matched_keywords"] = "; ".join(
        matched
    )

    row["validation"] = label

    row["validation_type"] = validation_type

    row["expected_answer"] = expected

    row["essential_keyword_coverage"] = round(
        essential_kw,
        3
    )

    row["essential_matched_keywords"] = "; ".join(
        essential_matched
    )

    row["concept_match"] = (
        "True"
        if has_concept_match
        else "False"
    )

    row["entity_match"] = (
        "True"
        if entity_match
        else "False"
    )

    return row


# =========================================================
# Main
# =========================================================

def main():

    if not INPUT_FILE.exists():

        print(
            f"Input file not found: {INPUT_FILE}"
        )

        return

    rows = []

    with open(
        INPUT_FILE,
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            rows.append(
                validate_row(row)
            )

    if not rows:

        print(
            "No benchmark results found."
        )

        return

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fieldnames = list(
        rows[0].keys()
    )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(rows)

    # -----------------------------------------------------
    # Summary
    # -----------------------------------------------------

    total = len(rows)

    correct = sum(
        r["validation"] == "correct"
        for r in rows
    )

    partial = sum(
        r["validation"] == "partial"
        for r in rows
    )

    incorrect = sum(
        r["validation"] == "incorrect"
        for r in rows
    )

    print("=" * 60)
    print(
        "Benchmark validation completed"
    )
    print(
        f"Validated samples : {total}"
    )
    print(
        f"Correct           : {correct}"
    )
    print(
        f"Partial           : {partial}"
    )
    print(
        f"Incorrect         : {incorrect}"
    )
    print(
        f"Output            : {OUTPUT_FILE}"
    )
    print("=" * 60)


if __name__ == "__main__":
    main()




