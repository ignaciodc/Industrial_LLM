"""
pipeline.py

Reusable execution pipeline for the interactive application
and the experimental benchmark.
"""
from enum import Enum
from agent.planner import plan
from agent.tool_router import execute_tool
from agent.evidence_builder import build_evidence
from agent.hypothesis_validator import validate_hypothesis
from agent.response_formatter import format_machine_summary
from agent.llm_interface import (
    generate_answer,
    ExecutionMode
)
import time
from RAG.retriever import retrieve

class PipelineMode(Enum):
    LLM = "LLM"
    RAG = "RAG"
    TOOL = "TOOL"
    PROPOSED = "PROPOSED"
    # Ablation variants of PROPOSED (same planner, tool and evidence record):
    DATA = "DATA"                  # LLM + machine evidence only (no validator, no handbook)
    NO_VALIDATOR = "NO_VALIDATOR"  # PROPOSED without the hypothesis annotation
    NO_HANDBOOK = "NO_HANDBOOK"    # PROPOSED without the retrieved handbook sections
    # Same prompt template as PROPOSED, with neither the hypothesis annotation nor the handbook
    # (the evidence-only variant DATA uses the simpler TOOL template, so it differs in the prompt):
    NEITHER = "NEITHER"

def run_pipeline(
    question: str,
    mode: PipelineMode = PipelineMode.PROPOSED,
    verbose: bool = False,
):
    """
    Execute one pipeline configuration.

    Returns
    -------
    dict
        Pipeline outputs and execution times.
    """

    # -----------------------------------------------------
    # Initialize outputs
    # -----------------------------------------------------

    plan_result = None
    tool_result = None
    formatted_summary = None
    evidence = None
    hypothesis = None
    context_chunks = None
    answer = None

    # -----------------------------------------------------
    # Timing
    # -----------------------------------------------------

    planning_time = 0.0
    tool_time = 0.0
    evidence_time = 0.0
    validation_time = 0.0
    rag_time = 0.0
    generation_time = 0.0

    total_start = time.perf_counter()

    # =====================================================
    # LLM ONLY
    # =====================================================

    if mode == PipelineMode.LLM:

        t0 = time.perf_counter()

        answer = generate_answer(
        mode=ExecutionMode.LLM,
        question=question,
        evidence=evidence,
        context_chunks=context_chunks,
        hypothesis=hypothesis
    )

        generation_time = time.perf_counter() - t0

    # =====================================================
    # RAG ONLY
    # =====================================================

    elif mode == PipelineMode.RAG:

        t0 = time.perf_counter()

        context_chunks = retrieve(question,top_k=2)

        rag_time = time.perf_counter() - t0

        t0 = time.perf_counter()

        answer = generate_answer(
            mode=ExecutionMode.RAG,
            question=question,
            context_chunks=context_chunks,
        )

        generation_time = time.perf_counter() - t0

    # =====================================================
    # TOOL BASELINE
    # =====================================================

    elif mode == PipelineMode.TOOL:

        t0 = time.perf_counter()
        plan_result = plan(question)
        planning_time = time.perf_counter() - t0

        if plan_result["machine_id"]:

            t0 = time.perf_counter()
            tool_result = execute_tool(plan_result)
            tool_time = time.perf_counter() - t0

            formatted_summary = format_machine_summary(tool_result)

            t0 = time.perf_counter()
            evidence = build_evidence(tool_result)
            evidence_time = time.perf_counter() - t0

            answer = formatted_summary

        else:

            answer = "No machine identifier found in the question."

    # =====================================================
    # PROPOSED E-RAG
    # =====================================================

    elif mode in (PipelineMode.PROPOSED, PipelineMode.DATA, PipelineMode.NO_VALIDATOR,
                  PipelineMode.NO_HANDBOOK, PipelineMode.NEITHER):

        use_validator = mode in (PipelineMode.PROPOSED, PipelineMode.NO_HANDBOOK)
        use_handbook = mode in (PipelineMode.PROPOSED, PipelineMode.NO_VALIDATOR)

        t0 = time.perf_counter()

        plan_result = plan(question)

        planning_time = time.perf_counter() - t0

        if plan_result["machine_id"]:

            t0 = time.perf_counter()

            tool_result = execute_tool(plan_result)

            tool_time = time.perf_counter() - t0

            formatted_summary = format_machine_summary(tool_result)

            t0 = time.perf_counter()

            evidence = build_evidence(tool_result)

            evidence_time = time.perf_counter() - t0

            if use_validator:

                t0 = time.perf_counter()

                hypothesis = validate_hypothesis(
                    question,
                    evidence,
                )

                validation_time = time.perf_counter() - t0

        if use_handbook:

            t0 = time.perf_counter()

            context_chunks = retrieve(question,top_k=2)

            rag_time = time.perf_counter() - t0

        t0 = time.perf_counter()

        answer = generate_answer(
            mode=(ExecutionMode.TOOL if mode == PipelineMode.DATA
                  else ExecutionMode.PROPOSED),
            question=question,
            evidence=evidence,
            context_chunks=context_chunks,
            hypothesis=hypothesis,
        )

        generation_time = time.perf_counter() - t0

    else:

        raise ValueError(
            f"Unsupported execution mode: {mode}"
        )

    total_time = time.perf_counter() - total_start

    # =====================================================
    # Verbose
    # =====================================================

    if verbose:

        print("\n" + "=" * 70)
        print(f"MODE: {mode.value}")
        print("=" * 70)

        print("\nQUESTION")
        print(question)

        print("\nPLAN")
        print(plan_result)

        print("\nTOOL RESULT")
        print(tool_result)

        print("\nFORMATTED SUMMARY")
        print(formatted_summary)

        print("\nEVIDENCE")
        print(evidence)

        print("\nHYPOTHESIS")
        print(hypothesis)

        print("\nRETRIEVED CONTEXT")
        print(context_chunks)

        print("\nANSWER")
        print(answer)

        print("\nTIMING")

        print(f"Planning      : {planning_time:.4f} s")
        print(f"Tool          : {tool_time:.4f} s")
        print(f"Evidence      : {evidence_time:.4f} s")
        print(f"Validation    : {validation_time:.4f} s")
        print(f"RAG           : {rag_time:.4f} s")
        print(f"Generation    : {generation_time:.4f} s")
        print(f"Total         : {total_time:.4f} s")

        print()

    # =====================================================
    # Output
    # =====================================================

    return {

        "success": True,

        "mode": mode.value,

        "question": question,

        "plan": plan_result,

        "tool_result": tool_result,

        "formatted_summary": formatted_summary,

        "evidence": evidence,

        "hypothesis": hypothesis,

        "context_chunks": context_chunks,

        "answer": answer,

        "planning_time": planning_time,

        "tool_time": tool_time,

        "evidence_time": evidence_time,

        "validation_time": validation_time,

        "rag_time": rag_time,

        "generation_time": generation_time,

        "total_time": total_time,

    }

    