from experiments.pipeline import run_pipeline, PipelineMode


QUESTIONS = [
    "Which tool is recommended after Calculate_CTTAnalysis?",
    "What inputs are required for Calculate_OEEComponents?",
    "What outputs are expected from Calculate_QualityAnalysis?",
    "How can the results of Calculate_CTTAnalysis be validated?",
    "Which analysis normally follows Auto_Random_Forest in a complete workflow?",
    "What tool should be used after Auto_Random_Forest?"
]


for question in QUESTIONS:

    print("\n" + "=" * 80)
    print("QUESTION")
    print(question)
    print("=" * 80)

    result = run_pipeline(
        question,
        mode=PipelineMode.RAG,
        verbose=False,
    )

    print("\nANSWER")
    print(result["answer"])

    print("\nRETRIEVED CONTEXT")
    for chunk in result["context_chunks"]:
        print("-" * 80)
        print(chunk)