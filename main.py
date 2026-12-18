"""
Interactive / command-line entry point of the E-RAG pipeline.

Examples
--------
  python main.py                                   # interactive, PROPOSED mode
  python main.py -q "What is the mean temperature of M9?"
  python main.py -q "Is the cycle time of M13 increasing?" --mode TOOL   # no LLM needed
  python main.py --mode RAG --verbose

It simply wraps experiments.pipeline.run_pipeline, the same code path used by
the benchmark, so interactive answers and benchmark answers are identical.
"""
import argparse

from experiments.pipeline import PipelineMode, run_pipeline


def answer_question(question: str, mode: PipelineMode, verbose: bool = False) -> dict:
    return run_pipeline(question=question, mode=mode, verbose=verbose)


def interactive_mode(mode: PipelineMode, verbose: bool):
    print(f"E-RAG interactive mode [{mode.value}] - type 'exit' to quit")
    while True:
        try:
            question = input("Question: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        result = answer_question(question, mode, verbose)
        print("\n" + str(result["answer"]) + f"\n({result['total_time']:.2f} s)\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("-q", "--question", help="Answer a single question and exit")
    parser.add_argument(
        "--mode",
        choices=[m.name for m in PipelineMode],
        default=PipelineMode.PROPOSED.name,
        help="LLM | RAG | TOOL | PROPOSED (default)",
    )
    parser.add_argument("--verbose", action="store_true", help="Print intermediate stages")
    args = parser.parse_args()
    mode = PipelineMode[args.mode]

    if args.question:
        result = answer_question(args.question, mode, args.verbose)
        print(result["answer"])
    else:
        interactive_mode(mode, args.verbose)


if __name__ == "__main__":
    main()
