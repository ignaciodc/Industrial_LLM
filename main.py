from agent.planner import plan
from agent.tool_router import execute_tool
from agent.evidence_builder import build_evidence
from agent.llm_interface import generate_answer
from agent.hypothesis_validator import validate_hypothesis
from agent.response_formatter import format_machine_summary

from RAG.retriever import retrieve


# ---------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------

def run_pipeline(
    question: str,
    use_planner: bool = True,
    use_tools: bool = True,
    use_evidence: bool = True,
    use_validation: bool = True,
    use_rag: bool = True,
    use_llm: bool = True,
    verbose: bool = False,
):
    """
    Execute one complete pipeline.

    Returns a dictionary that can be used by benchmark.py.
    """

    result = {
        "question": question,
        "plan": None,
        "tool_result": None,
        "formatted_summary": None,
        "evidence": None,
        "hypothesis": None,
        "context_chunks": None,
        "answer": None,
    }

    # ---------------------------------------------------------
    # 1. Planner
    # ---------------------------------------------------------

    if use_planner:

        result["plan"] = plan(question)

        if verbose:
            print("PLAN")
            print(result["plan"])
            print()

    # ---------------------------------------------------------
    # 2. Tool execution
    # ---------------------------------------------------------

    if use_tools and result["plan"]:

        result["tool_result"] = execute_tool(result["plan"])

        result["formatted_summary"] = format_machine_summary(
            result["tool_result"]
        )

        if verbose:

            print("FORMATTED SUMMARY")
            print(result["formatted_summary"])
            print()

    # ---------------------------------------------------------
    # 3. Evidence
    # ---------------------------------------------------------

    if use_evidence and result["tool_result"]:

        result["evidence"] = build_evidence(
            result["tool_result"]
        )

        if verbose:

            print("EVIDENCE")
            print(result["evidence"])
            print()

    # ---------------------------------------------------------
    # 4. Validation
    # ---------------------------------------------------------

    if (
        use_validation
        and result["evidence"]
    ):

        result["hypothesis"] = validate_hypothesis(
            question,
            result["evidence"]
        )

        if verbose:

            print("HYPOTHESIS")
            print(result["hypothesis"])
            print()

    # ---------------------------------------------------------
    # 5. RAG
    # ---------------------------------------------------------

    if use_rag:

        result["context_chunks"] = retrieve(question)

        if verbose:

            print("RETRIEVED CONTEXT")
            print(result["context_chunks"])
            print()

    # ---------------------------------------------------------
    # 6. Final LLM
    # ---------------------------------------------------------

    if use_llm:

        if (
            result["tool_result"]
            and result["evidence"]
            and not all(
                value is None
                for value in result["evidence"].values()
                if not isinstance(value, list)
            )
        ):

            result["answer"] = generate_answer(

                question,

                result["evidence"],

                result["context_chunks"],

                result["hypothesis"]

            )

            if verbose:

                print("FINAL ANSWER\n")
                print(result["answer"])
                print()

    return result


# ---------------------------------------------------------------------
# Interactive mode
# ---------------------------------------------------------------------

def interactive_mode():

    while True:

        print("💬 Ask about the handbook (type 'exit' to quit)")

        question = input("Ask question: ").strip()

        if question.lower() in ["exit", "quit"]:

            print("👋 Goodbye!")

            break

        if not question:

            print("Please enter a valid question.\n")

            continue

        print("\n" + "#" * 70 + "\n")

        result = run_pipeline(

            question,

            verbose=True

        )

        if result["answer"] is None:

            print(
                "No answer could be generated.\n"
            )

        print("\n" + "#" * 70 + "\n")


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------

def main():

    interactive_mode()


if __name__ == "__main__":

    main()