
# RAG/retriever.py

import sqlite3
import numpy as np
import os
import re
from pathlib import Path




# ============================================================
# PATHS
# ============================================================
DB = Path(__file__).resolve().parents[1] / "index" / "vector_index.db"


#BASE_DIR = Path(__file__).resolve().parent.parent

# DB = BASE_DIR / "index" / "vector_index.db"


# ============================================================
# EMBEDDING MODEL
# ============================================================

_model = None


def get_model():
    """Load the embedding model lazily (TOOL/LLM modes never need it)."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model




# ============================================================
# KNOWN TOOLS
# ============================================================

KNOWN_TOOLS = [
    "Calculate_CTTAnalysis",
    "Calculate_OEEComponents",
    "Calculate_QualityAnalysis",
    "Auto_Random_Forest",
    "XGBoost",
    "ChangeOverAnalysis",
    "QualityAnalysis",
    "OEEComponents",
]


# ============================================================
# SIMILARITY
# ============================================================

def cosine_similarity(a, b):
    """
    Calculate cosine similarity between two vectors.
    """

    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)

    denominator = (
        np.linalg.norm(a) *
        np.linalg.norm(b)
    )

    if denominator == 0:
        return 0.0

    return float(
        np.dot(a, b) / denominator
    )


# ============================================================
# NORMALIZATION
# ============================================================

def normalize_text(text):
    """
    Normalize text for lightweight lexical matching.
    """

    text = text.lower()

    text = text.replace("_", " ")
    text = text.replace("-", " ")

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ============================================================
# TOOL DETECTION
# ============================================================

def detect_mentioned_tools(query):
    """
    Return tools explicitly mentioned in the question.
    """

    query_normalized = normalize_text(query)

    found = []

    for tool in KNOWN_TOOLS:

        tool_normalized = normalize_text(tool)

        if tool_normalized in query_normalized:

            found.append(tool)

    return found


# ============================================================
# WORKFLOW DETECTION
# ============================================================

def is_workflow_question(query):
    """
    Detect questions asking for a next step / follow-up tool.
    """

    query_normalized = normalize_text(query)

    workflow_patterns = [
        r"\bafter\b",
        r"\bnext\b",
        r"\bfollow\b",
        r"\bfollows\b",
        r"\bfollowing\b",
        r"\brecommended\b",
        r"\brecommend\b",
        r"\bnext step\b",
        r"\bcomplete workflow\b",
        r"\bworkflow\b",
    ]

    return any(
        re.search(pattern, query_normalized)
        for pattern in workflow_patterns
    )


# ============================================================
# TOPIC DETECTION
# ============================================================

def get_topic(text):
    """
    Extract TOPIC value from a handbook chunk.
    """

    match = re.search(
        r"TOPIC:([^\n]+)",
        text,
        flags=re.IGNORECASE
    )

    if not match:
        return ""

    return match.group(1).strip().lower()


# ============================================================
# TOOL IN CHUNK
# ============================================================

def chunk_mentions_tool(text, tool):
    """
    Check whether a chunk belongs to / explicitly references
    the requested tool.
    """

    text_normalized = normalize_text(text)
    tool_normalized = normalize_text(tool)

    return tool_normalized in text_normalized


# ============================================================
# NEXT SECTION
# ============================================================

def has_next_section(text):
    """
    Detect whether a chunk contains a NEXT section.
    """

    return bool(
        re.search(
            r"\bNEXT\s*:",
            text,
            flags=re.IGNORECASE
        )
    )


# ============================================================
# WORKFLOW CHUNK
# ============================================================

def is_workflow_chunk(text):
    """
    Detect explicit workflow chunks.
    """

    topic = get_topic(text)

    return topic == "workflow"


# ============================================================
# OVERVIEW CHUNK
# ============================================================

def is_overview_chunk(text):
    """
    Detect overview chunks.
    """

    topic = get_topic(text)

    return topic == "overview"


# ============================================================
# RERANKING
# ============================================================

def rerank_score(
    semantic_score,
    text,
    query,
    mentioned_tools,
    workflow_question,
):
    """
    Combine semantic similarity with targeted lexical routing.

    Important:
    The lexical bonuses are intentionally conditional.
    We do NOT reward every NEXT section equally.
    """

    score = semantic_score

    text_normalized = normalize_text(text)

    # --------------------------------------------------------
    # GENERAL QUERY-TERM MATCH
    # --------------------------------------------------------

    query_terms = set(
        normalize_text(query).split()
    )

    text_terms = set(
        text_normalized.split()
    )

    if query_terms:

        overlap = (
            len(query_terms & text_terms)
            / len(query_terms)
        )

        score += 0.05 * overlap

    # --------------------------------------------------------
    # WORKFLOW QUESTIONS
    # --------------------------------------------------------

    if workflow_question:

        # ----------------------------------------------------
        # If a specific tool was mentioned, strongly prefer
        # chunks belonging to that tool.
        # ----------------------------------------------------

        if mentioned_tools:

            tool_match = any(
                chunk_mentions_tool(
                    text,
                    tool
                )
                for tool in mentioned_tools
            )

            if tool_match:

                # Exact tool appears in the chunk.
                score += 0.12

                # Overview is particularly useful because
                # NEXT is normally defined there.
                if is_overview_chunk(text):

                    score += 0.12

                # Explicit NEXT section is highly relevant.
                if has_next_section(text):

                    score += 0.20

            else:

                # A generic workflow chunk that does not
                # mention the requested tool should not
                # receive the NEXT bonus.
                pass

        else:

            # No explicit tool in question.
            # Keep only a small generic workflow bonus.
            if is_workflow_chunk(text):

                score += 0.08

    # --------------------------------------------------------
    # RETURN
    # --------------------------------------------------------

    return score


# ============================================================
# RETRIEVAL
# ============================================================

def retrieve(query, top_k=2):
    """
    Retrieve the top_k most relevant handbook chunks.

    Retrieval consists of:

    1. Semantic similarity using MiniLM.
    2. Lightweight lexical routing.
    3. Targeted reranking for workflow questions.

    The reranking is deliberately conservative so that
    unrelated NEXT sections cannot dominate the retrieval.
    """

    if not query or not query.strip():

        return []

    if top_k <= 0:

        return []

    if not DB.exists():

        raise FileNotFoundError(
            f"Vector database not found: {DB}"
        )

    # ========================================================
    # LOAD DATABASE
    # ========================================================

    conn = sqlite3.connect(
        str(DB)
    )

    try:

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id, text, embedding
            FROM chunks
            """
        )

        rows = cursor.fetchall()

    finally:

        conn.close()

    if not rows:

        return []

    # ========================================================
    # QUERY EMBEDDING
    # ========================================================

    query_emb = get_model().encode(
        query,
        convert_to_numpy=True
    ).astype(np.float32)

    # ========================================================
    # QUERY ANALYSIS
    # ========================================================

    mentioned_tools = detect_mentioned_tools(
        query
    )

    workflow_question = is_workflow_question(
        query
    )

    # ========================================================
    # SCORE
    # ========================================================

    scored = []

    for chunk_id, text, emb_blob in rows:

        emb = np.frombuffer(
            emb_blob,
            dtype=np.float32
        )

        semantic_score = cosine_similarity(
            query_emb,
            emb
        )

        final_score = rerank_score(
            semantic_score=semantic_score,
            text=text,
            query=query,
            mentioned_tools=mentioned_tools,
            workflow_question=workflow_question,
        )

        scored.append(
            (
                final_score,
                semantic_score,
                chunk_id,
                text,
            )
        )

    # ========================================================
    # SORT
    # ========================================================

    scored.sort(
        key=lambda item: item[0],
        reverse=True,
    )

    # ========================================================
    # DEBUG
    # ========================================================

    if os.environ.get("ERAG_VERBOSE", "0") == "1":

    # --------------------------------------------------------
    # RETURN
    # --------------------------------------------------------

    return score


# ============================================================
# RETRIEVAL
# ============================================================

def retrieve(query, top_k=2):
    """
    Retrieve the top_k most relevant handbook chunks.

    Retrieval consists of:

    1. Semantic similarity using MiniLM.
    2. Lightweight lexical routing.
    3. Targeted reranking for workflow questions.

    The reranking is deliberately conservative so that
    unrelated NEXT sections cannot dominate the retrieval.
    """

    if not query or not query.strip():

        return []

    if top_k <= 0:

        return []

    if not DB.exists():

        raise FileNotFoundError(
            f"Vector database not found: {DB}"
        )

    # ========================================================
    # LOAD DATABASE
    # ========================================================

    conn = sqlite3.connect(
        str(DB)
    )

    try:

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id, text, embedding
            FROM chunks
            """
        )

        rows = cursor.fetchall()

    finally:

        conn.close()

    if not rows:

        return []

    # ========================================================
    # QUERY EMBEDDING
    # ========================================================

    query_emb = get_model().encode(
        query,
        convert_to_numpy=True
    ).astype(np.float32)

    # ========================================================
    # QUERY ANALYSIS
    # ========================================================

    mentioned_tools = detect_mentioned_tools(
        query
    )

    workflow_question = is_workflow_question(
        query
    )

    # ========================================================
    # SCORE
    # ========================================================

    scored = []

    for chunk_id, text, emb_blob in rows:

        emb = np.frombuffer(
            emb_blob,
            dtype=np.float32
        )

        semantic_score = cosine_similarity(
            query_emb,
            emb
        )

        final_score = rerank_score(
            semantic_score=semantic_score,
            text=text,
            query=query,
            mentioned_tools=mentioned_tools,
            workflow_question=workflow_question,
        )

        scored.append(
            (
                final_score,
                semantic_score,
                chunk_id,
                text,
            )
        )

    # ========================================================
    # SORT
    # ========================================================

    scored.sort(
        key=lambda item: item[0],
        reverse=True,
    )

    # ========================================================
    # DEBUG
    # ========================================================

    print()
    print(
        f"QUERY: {query}"
    )

    print(
        f"WORKFLOW QUESTION: {workflow_question}"
    )

    print(
        f"MENTIONED TOOLS: {mentioned_tools}"
    )

    print(
        "=" * 80
    )

    for (
        final_score,
        semantic_score,
        chunk_id,
        text,
    ) in scored[:top_k]:

        print(
            f"FINAL : {final_score:.6f}"
        )

        print(
            f"SEM   : {semantic_score:.6f}"
        )

        print(
            chunk_id
        )

        print(
            text[:800]
        )

        print(
            "=" * 80
        )

    # ========================================================
    # RETURN
    # ========================================================

    return [
        text
        for (
            _,
            _,
            _,
            text
        ) in scored[:top_k]
    ]
