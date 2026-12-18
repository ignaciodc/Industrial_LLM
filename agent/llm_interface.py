# ============================================================
# llm_interface.py
# Part 1 / 2
# ============================================================

"""
LLM interface for the industrial RAG system.

Supported modes
---------------
- proposed : Full E-RAG pipeline
- tool      : Machine evidence only
- rag       : Manual knowledge only
- llm       : Plain LLM

The benchmark simply changes the mode parameter.
"""

from __future__ import annotations

import re

from llama_cpp import Llama

from enum import Enum

class ExecutionMode(Enum):
    PROPOSED = "proposed"
    TOOL = "tool"
    RAG = "rag"
    LLM = "llm"


# ============================================================
# LLM INITIALIZATION
# ============================================================

from llama_cpp import Llama

# Singleton instance
_llm = None


def get_llm():
    """
    Lazily initialize the LLM instance.

    The model is loaded only once and then reused by the
    interactive application and all benchmark executions.
    """
    global _llm

    if _llm is None:

        _llm = Llama(
            model_path="models/llama-3.1-8b.gguf",
            n_ctx=1024,
            n_threads=4,
            n_gpu_layers=-1,
            seed=42,
            use_mlock=True,
            low_vram=False,
            verbose=True,
        )

    return _llm


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def fmt(value, unit=""):

    if value is None:
        return "N/A"

    try:
        return f"{float(value):.2f}{unit}"

    except Exception:

        return f"{value}{unit}"


def trend_label(value):

    if value is None:

        return "unavailable"

    try:

        value = float(value)

    except Exception:

        return "unavailable"

    if value > 0.10:

        return f"increasing ({value:.2f} s/cycle)"

    elif value < -0.10:

        return f"decreasing ({abs(value):.2f} s/cycle)"

    return f"stable ({value:.2f} s/cycle)"


# ============================================================
# OBJECTIVE EVIDENCE EXTRACTION
# ============================================================

def prepare_evidence(evidence):

    evidence = evidence or {}

    machine = evidence.get("machine") or "Unknown machine"

    cycle_mean = evidence.get(
        "mean_cycle_time",
        evidence.get("cycle_time_mean")
    )

    cycle_std = evidence.get(
        "std_cycle_time",
        evidence.get("cycle_time_std")
    )

    cycle_trend = evidence.get("cycle_trend")

    mean_temp = evidence.get("mean_temperature")

    mean_vibration = evidence.get("mean_vibration")

    mean_torque = evidence.get("mean_torque")

    anomaly_detected = False

    anomaly_list = []

    if (
        cycle_trend is not None
        and abs(cycle_trend) > 0.15
    ):

        anomaly_detected = True

        anomaly_list.append("cycle trend")

    if (
        mean_temp is not None
        and not (68 <= mean_temp <= 72)
    ):

        anomaly_detected = True

        anomaly_list.append("temperature")

    if (
        mean_vibration is not None
        and not (1.5 <= mean_vibration <= 2.5)
    ):

        anomaly_detected = True

        anomaly_list.append("vibration")

    if (
        mean_torque is not None
        and not (45 <= mean_torque <= 55)
    ):

        anomaly_detected = True

        anomaly_list.append("torque")

    if anomaly_detected:

        machine_status = (
            "Machine is not stable. Inspection is recommended."
        )

    else:

        machine_status = (
            "Machine is operating normally."
        )

    return {

        "machine": machine,

        "cycle_mean": cycle_mean,

        "cycle_std": cycle_std,

        "cycle_trend": trend_label(cycle_trend),

        "temperature": mean_temp,

        "vibration": mean_vibration,

        "torque": mean_torque,

        "anomaly_detected": anomaly_detected,

        "anomaly_list": anomaly_list,

        "machine_status": machine_status

    }


# ============================================================
# PROMPT BUILDERS
# ============================================================

def build_llm_prompt(question):

    return f"""
You are an industrial AI assistant.

Answer the user's question professionally.

Question:

{question}

Rules:

- Maximum two sentences.
- Be concise.
- If you do not know the answer,
  explicitly say so.

Answer:
"""

'''
def build_rag_prompt(question, context_chunks):

    context = ""

    if context_chunks:
        context = "\n\n".join(context_chunks)
        context = context[:1200]

    return f"""
You are an industrial handbook question-answering system.

Use ONLY the handbook text below.

Question:
{question}

Handbook:
{context}

Instructions:
- Find the answer in the handbook.
- If the handbook contains a NEXT section with multiple items,
  and the question asks what comes next, select the FIRST item
  in the NEXT list.
- If the handbook contains the answer, give the answer directly.
- Do not use outside knowledge.
- Do not explain your reasoning.
- Do not repeat the question.
- Answer in one short sentence.

Answer:
"""
'''

def build_rag_prompt(question, context_chunks):

    context = ""

    if context_chunks:
        context = "\n\n".join(context_chunks)
        context = context[:1200]

    return f"""
You are an industrial handbook question-answering system.

Use ONLY the handbook text below.

Question:
{question}

Handbook:
{context}

Instructions:
- Answer only from the handbook.
- If the answer is explicitly present in OUTPUT, INPUTS, NEXT, or STEPS, use that information.
- For a question asking what comes after a tool or analysis, answer with
  ONLY the tool or analysis named in the FIRST relevant NEXT item.
  Do not reproduce the condition, explanation, or surrounding text from that item.
- Include the condition only if it is part of that first NEXT item.
- Do not include later NEXT items.
- Do not repeat information.
- Do not explain your reasoning.
- Do not quote the handbook.
- Do not use outside knowledge.
- Do not repeat the question.
- Answer in one short sentence.

Answer:
"""



def build_tool_prompt(question, prepared):

    return f"""
You are an industrial monitoring assistant.

Question

{question}

Machine

{prepared["machine"]}

Mean cycle time

{fmt(prepared["cycle_mean"], " s")}

Cycle deviation

{fmt(prepared["cycle_std"], " s")}

Cycle trend

{prepared["cycle_trend"]}

Temperature

{fmt(prepared["temperature"], " °C")}

Vibration

{fmt(prepared["vibration"])}

Torque

{fmt(prepared["torque"])}

Machine status

{prepared["machine_status"]}

Detected anomalies

{", ".join(prepared["anomaly_list"]) if prepared["anomaly_list"] else "none"}

Rules

- Use ONLY machine evidence.

- Ignore external knowledge.

- Maximum two sentences.

Answer:
"""







# ============================================================
# PROPOSED SYSTEM PROMPT
# ============================================================

def build_proposed_prompt(
    question,
    prepared,
    context_chunks,
    hypothesis
):

    context = ""

    if context_chunks:

        context = "\n\n".join(context_chunks)
        context = context[:1200]

    hypothesis_text = "Not available"

    if isinstance(hypothesis, dict):

        detected = hypothesis.get(
            "hypothesis_detected",
            "None"
        )

        supported = hypothesis.get(
            "supported",
            False
        )

        reason = hypothesis.get(
            "reason",
            ""
        )

        hypothesis_text = (
            f"Hypothesis: {detected}\n"
            f"Supported: {supported}\n"
            f"Reason: {reason}"
        )

    elif isinstance(hypothesis, str):

        hypothesis_text = hypothesis

    return f"""
You are an industrial monitoring assistant.

Your goal is to answer using the following priority:

1. Machine evidence
2. Hypothesis validation
3. Retrieved handbook sections

Use the handbook whenever it contains information
relevant to the question.

If the answer can be inferred by combining the
retrieved handbook sections with the machine evidence,
answer it.

Only reply "Information unavailable"
when neither the machine evidence nor the retrieved
handbook contains enough information.

Never invent facts.

Question:

{question}

Machine

{prepared["machine"]}

Mean cycle time

{fmt(prepared["cycle_mean"], " s")}

Cycle deviation

{fmt(prepared["cycle_std"], " s")}

Cycle trend

{prepared["cycle_trend"]}

Temperature

{fmt(prepared["temperature"], " °C")}

Vibration

{fmt(prepared["vibration"])}

Torque

{fmt(prepared["torque"])}

Machine status

{prepared["machine_status"]}

Detected anomalies

{", ".join(prepared["anomaly_list"]) if prepared["anomaly_list"] else "none"}

Hypothesis validation

{hypothesis_text}

Industrial handbook

{context}

Rules

- Machine evidence has highest priority.

- Handbook is secondary.

- Never invent missing information.

- Maximum two sentences.

Answer:
"""


# ============================================================
# LLM EXECUTION
# ============================================================

def call_llm(prompt):

    model = get_llm()

    output = model(
        prompt,
        max_tokens=40,
        temperature=0.0,
        top_p=1.0,
        stop=[
            "\n\n",
            "You are an industrial handbook",
            "Question:",
            "Handbook:",
            "Answer:",
            "###",
        ],
    )

    print("=" * 80)
    print("PROMPT")
    print(prompt)
    print("=" * 80)

    print("=" * 80)
    print("RAW OUTPUT")
    print(repr(output["choices"][0]["text"]))
    print("=" * 80)

    return output["choices"][0]["text"]


# ============================================================
# RESPONSE CLEANING
# ============================================================
'''
def clean_answer(text):

    if text is None:
        return ""

    text = " ".join(text.split())

    # Eliminar patrones de autocorrección generados por el modelo.
    if "Answer:" in text:
        text = text.split("Answer:", 1)[0].strip()

    if "Corrected Answer:" in text:
        text = text.split("Corrected Answer:", 1)[0].strip()

    # El modelo puede añadir "Information unavailable."
    # después de haber dado ya una respuesta válida.
    if "Information unavailable." in text:

        before = text.split(
            "Information unavailable.",
            1
        )[0].strip()

        if before:
            text = before

    markers = [
        "Note:",
        "Checklist:",
        "Explanation:",
        "Feedback:",
        "###"
    ]

    for marker in markers:

        if marker in text:
            text = text.split(
                marker,
                1
            )[0].strip()

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text
    )

    return " ".join(
        sentences[:2]
    ).strip()
'''


def clean_answer(text):
    """
    Clean raw LLM output while preserving the semantic answer.

    Goals:
    - Remove common LLM meta-commentary.
    - Remove answer/correction wrappers.
    - Remove duplicated answer sections.
    - Preserve conditional wording and useful context.
    - Avoid cutting valid sentences such as "However..." or "Therefore...".
    - Limit the final answer to two sentences.
    """

    if text is None:
        return ""

    text = str(text).strip()

    if not text:
        return ""

    # --------------------------------------------------------
    # Normalize whitespace
    # --------------------------------------------------------

    text = re.sub(r"\s+", " ", text).strip()

    # --------------------------------------------------------
    # Remove wrappers appearing at the beginning
    # --------------------------------------------------------

    prefixes = [
        "The correct answer is:",
        "The correct response is:",
        "Corrected Answer:",
        "Answer:",
    ]

    changed = True

    while changed:

        changed = False

        for prefix in prefixes:

            if text.startswith(prefix):

                text = text[len(prefix):].strip()

                changed = True

                break

    # --------------------------------------------------------
    # Cut explicit meta-commentary
    #
    # IMPORTANT:
    # Do NOT cut on "However," or "Therefore," because these
    # can legitimately belong to the answer.
    # --------------------------------------------------------

    meta_markers = [
        "Note:",
        "Checklist:",
        "Explanation:",
        "Feedback:",
        "The correct answer is:",
        "The correct response is:",
        "I made a mistake",
        "The handbook does not provide",
        "The handbook does not contain",
    ]

    positions = []

    for marker in meta_markers:

        pos = text.find(marker)

        if pos > 0:
            positions.append(pos)

    if positions:

        text = text[:min(positions)].strip()

    # --------------------------------------------------------
    # Handle repeated "Answer:" blocks
    # --------------------------------------------------------

    marker = "Answer:"

    if marker in text:

        parts = text.split(marker)

        # If meaningful text exists before the first Answer:
        # keep the text before it.
        if parts[0].strip():

            text = parts[0].strip()

        else:

            # Otherwise use the first actual answer section.
            text = parts[1].strip()

    # --------------------------------------------------------
    # Remove obvious duplicated consecutive sentences
    # --------------------------------------------------------

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text
    )

    cleaned_sentences = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        # Avoid exact duplicate sentences.
        if sentence in cleaned_sentences:
            continue

        cleaned_sentences.append(sentence)

            # --------------------------------------------------------
    # Prefer a concise explicit tool/analysis answer
    #
    # Example:
    # "If bottleneck suspected: run OEEComponents to compare
    #  all stations. OEEComponents."
    #
    # In this pattern the second sentence is the concise answer
    # and the first sentence is a verbose restatement.
    # --------------------------------------------------------

    if len(cleaned_sentences) >= 2:

        first = cleaned_sentences[0]
        second = cleaned_sentences[1]

        tool_match = re.search(
            r"\b(?:run|use|select|choose)\s+([A-Za-z_][A-Za-z0-9_]*)\b",
            first,
            re.IGNORECASE
        )

        if tool_match:

            tool_name = tool_match.group(1)

            if re.search(
                rf"\b{re.escape(tool_name)}\b",
                second,
                re.IGNORECASE
            ):

                cleaned_sentences = [second]
    
    # --------------------------------------------------------
    # Keep maximum two sentences
    # --------------------------------------------------------

    text = " ".join(
        cleaned_sentences[:2]
    ).strip()

    # --------------------------------------------------------
    # Final cleanup
    # --------------------------------------------------------

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


# ============================================================
# PUBLIC API
# ============================================================

def generate_answer(
    mode: ExecutionMode,
    question: str,
    evidence=None,
    context_chunks=None,
    hypothesis=None
):
    """
    Generate an answer using one of the supported execution modes.
    """

    prepared = prepare_evidence(evidence)

    if mode == ExecutionMode.LLM:

        prompt = build_llm_prompt(
            question
        )

    elif mode == ExecutionMode.RAG:

        prompt = build_rag_prompt(
            question,
            context_chunks
        )

    elif mode == ExecutionMode.TOOL:

        prompt = build_tool_prompt(
            question,
            prepared
        )

    elif mode == ExecutionMode.PROPOSED:

        prompt = build_proposed_prompt(
            question,
            prepared,
            context_chunks,
            hypothesis
        )

    else:

        raise ValueError(
            f"Unsupported execution mode: {mode}"
        )

    print(f">>> Running mode: {mode.value}", flush=True)

    print("=" * 80)
    print("PROMPT")
    print(prompt)
    print("=" * 80)

    raw = call_llm(prompt)

    print("=" * 80)
    print("RAW LLM OUTPUT")
    print(raw)
    print("=" * 80)

    return clean_answer(raw)