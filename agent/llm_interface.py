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

from enum import Enum

class ExecutionMode(Enum):
    PROPOSED = "proposed"
    TOOL = "tool"
    RAG = "rag"
    LLM = "llm"


# ============================================================
# LLM INITIALIZATION
# ============================================================

import os
from pathlib import Path

from analytics.specs import SPECS, TREND_THRESHOLD, ROOT

# Model location can be overridden to compare several LLMs
# (e.g. ERAG_MODEL_PATH=models/other-model.gguf). Default: Hermes 3 Llama 3.1 8B GGUF (Q4_K_M).
MODEL_PATH = os.environ.get("ERAG_MODEL_PATH", str(ROOT / "models" / "Hermes-3-Llama-3.1-8B-Q4_K_M.gguf"))
MODEL_NAME = os.environ.get("ERAG_MODEL_NAME", Path(MODEL_PATH).stem)
VERBOSE = os.environ.get("ERAG_VERBOSE", "0") == "1"
# Generation settings. Defaults reproduce the main experiments (raw text completion, 40 tokens).
# ERAG_CHAT_TEMPLATE=1 wraps the same prompt text as one user message in the chat template stored
# in the GGUF file of the model; ERAG_MAX_TOKENS changes the generation limit.
CHAT_TEMPLATE = os.environ.get("ERAG_CHAT_TEMPLATE", "0") == "1"
MAX_TOKENS = int(os.environ.get("ERAG_MAX_TOKENS", "40"))

# Singleton instance
_llm = None


def gpu_offload_supported():
    """True when the installed llama-cpp-python build can offload layers to a GPU.

    Raises the original import error if llama-cpp-python cannot be loaded at all
    (e.g. a CUDA wheel whose CUDA DLLs are missing), so that this is not mistaken
    for "CPU only".
    """
    import llama_cpp
    return bool(llama_cpp.llama_supports_gpu_offload())


def get_llm():
    """
    Lazily initialize the LLM instance.

    The model is loaded only once and then reused by the
    interactive application and all benchmark executions.
    """
    global _llm

    if _llm is None:

        from llama_cpp import Llama  # imported lazily: TOOL mode needs no LLM

        _llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=1024,
            n_threads=4,
            n_gpu_layers=int(os.environ.get("ERAG_N_GPU_LAYERS", "-1")),
            seed=42,
            use_mlock=True,
            low_vram=False,
            verbose=VERBOSE,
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

    if value > TREND_THRESHOLD:
        return f"increasing ({value:.2f} s over the observation window)"

    elif value < -TREND_THRESHOLD:
        return f"decreasing ({abs(value):.2f} s over the observation window)"

    return f"stable ({value:.2f} s over the observation window)"


# ============================================================
# OBJECTIVE EVIDENCE EXTRACTION
# ============================================================

def prepare_evidence(evidence):
    """
    Convert the structured evidence into the values used by the prompts.

    When there is no usable evidence (no machine in the question, or no data
    for that machine) `has_evidence` is False and NO status is asserted.
    """

    evidence = evidence or {}

    machine = evidence.get("machine") or "Unknown machine"

    cycle_mean = evidence.get("mean_cycle_time", evidence.get("cycle_time_mean"))
    cycle_std = evidence.get("std_cycle_time", evidence.get("cycle_time_std"))
    cycle_trend = evidence.get("cycle_trend")
    mean_temp = evidence.get("mean_temperature")
    mean_vibration = evidence.get("mean_vibration")
    mean_torque = evidence.get("mean_torque")

    has_evidence = bool(evidence) and not evidence.get("error") and any(
        v is not None for v in (cycle_mean, mean_temp, mean_vibration, mean_torque)
    )

    anomaly_list = []
    out_list = []

    if has_evidence:

        labels = {
            "cycle_time": "cycle time",
            "temperature": "temperature",
            "vibration": "vibration",
            "torque": "torque",
        }

        out = evidence.get("out_of_range")

        if out is None:  # evidence built without the nominal-range check
            from analytics.specs import out_of_range
            out = out_of_range({
                "cycle_time": cycle_mean,
                "temperature": mean_temp,
                "vibration": mean_vibration,
                "torque": mean_torque,
            })

        out_list = [labels[name] for name in out]

        # last-sample anomalies (|z| > 2 w.r.t. the machine's own history)
        for item in evidence.get("anomaly_details") or []:
            if isinstance(item, dict):
                anomaly_list.append(str(item.get("parameter")).replace("_", " "))

        trending = cycle_trend is not None and abs(cycle_trend) > TREND_THRESHOLD

        machine_status = (
            "Machine is not stable. Inspection is recommended."
            if (out_list or anomaly_list or trending)
            else "Machine is operating normally."
        )

    else:

        machine_status = "Unknown: no machine data available."

    return {

        "has_evidence": has_evidence,

        "machine": machine,

        "cycle_mean": cycle_mean,

        "cycle_std": cycle_std,

        "cycle_trend": trend_label(cycle_trend),

        "temperature": mean_temp,

        "vibration": mean_vibration,

        "torque": mean_torque,

        "anomaly_detected": bool(anomaly_list),

        "anomaly_list": anomaly_list,

        "out_of_range_list": out_list,

        "machine_status": machine_status,

    }


def evidence_block(prepared):
    """Text block with the machine evidence used by the TOOL and PROPOSED prompts."""

    if not prepared.get("has_evidence"):
        return "No machine evidence is available for this question."

    return (
        f"Machine: {prepared['machine']}\n"
        f"Mean cycle time: {fmt(prepared['cycle_mean'], ' s')}\n"
        f"Cycle time standard deviation: {fmt(prepared['cycle_std'], ' s')}\n"
        f"Cycle trend: {prepared['cycle_trend']}\n"
        f"Mean temperature: {fmt(prepared['temperature'], ' °C')}\n"
        f"Mean vibration: {fmt(prepared['vibration'])}\n"
        f"Mean torque: {fmt(prepared['torque'])}\n"
        f"Machine status: {prepared['machine_status']}\n"
        f"Parameters outside nominal range: "
        f"{', '.join(prepared['out_of_range_list']) if prepared['out_of_range_list'] else 'none'}\n"
        f"Anomalies in the latest reading (more than 2 standard deviations from the machine's own history): "
        f"{', '.join(prepared['anomaly_list']) if prepared['anomaly_list'] else 'none'}"
    )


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

Machine evidence

{evidence_block(prepared)}

Rules

- Use ONLY the machine evidence above.

- If no machine evidence is available, reply "Information unavailable".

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

Machine evidence

{evidence_block(prepared)}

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

    # llama.cpp reuses the key-value cache of the previous prompt when the two share a prefix, which
    # makes the output of a call depend on which prompt was run just before it. Resetting the model
    # state makes every answer a function of its own prompt only (order-independent, reproducible).
    model.reset()

    stop = [
        "\n\n",
        "You are an industrial handbook",
        "Question:",
        "Handbook:",
        "Answer:",
        "###",
    ]

    if CHAT_TEMPLATE:
        chat = model.create_chat_completion(
            messages=[{"role": "user", "content": prompt.strip()}],
            max_tokens=MAX_TOKENS,
            temperature=0.0,
            top_p=1.0,
            stop=stop,
        )
        output = {"choices": [{"text": chat["choices"][0]["message"].get("content") or ""}]}
    else:
        output = model(
            prompt,
            max_tokens=MAX_TOKENS,
            temperature=0.0,
            top_p=1.0,
            stop=stop,
        )

    if VERBOSE:
        print("PROMPT\n" + prompt)
        print("RAW OUTPUT\n" + repr(output["choices"][0]["text"]))

    return output["choices"][0]["text"]


# ============================================================
# RESPONSE CLEANING
# ============================================================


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

    raw = call_llm(prompt)

    return clean_answer(raw)