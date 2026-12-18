"""
knowledge_graph.py

Build a structured knowledge graph from chunks2.jsonl.

Input:
    index/chunks2.jsonl

Output:
    experiments/datasets/knowledge_graph.json
"""

import json
import re
from pathlib import Path

INPUT_FILE = Path("index/chunks2.jsonl")
OUTPUT_FILE = Path("experiments/datasets/knowledge_graph.json")

# Tools that may appear in the NEXT section
KNOWN_TOOLS = [
    "Serial Search",
    "Settings",
    "CTT",
    "OEE",
    "Quality Analysis",
    "Base Analytics",
    "Advanced Analytics",
    "AutoRF",
    "Auto Random Forest",
    "Random Forest",
    "XGBoost",
    "Y By Category",
    "YByCategory",
    "PCA",
    "MLR",
    "AI-SPC",
    "SPC",
    "Monitoring",
]


def split_list(text: str) -> list[str]:
    """Convert a comma-separated string into a clean list."""
    if not text:
        return []

    return [item.strip() for item in text.split(",") if item.strip()]


def extract_section(text: str, section: str) -> str:
    """
    Extract the content of a section until the next SECTION:.

    Example:
        PITFALLS: ...
        VALIDATION: ...
    """
    pattern = rf"{section}:\s*(.*?)(?=\n[A-Z_ ]+?:|\nRID:|$)"

    match = re.search(pattern, text, flags=re.DOTALL)

    if match:
        return " ".join(match.group(1).split())

    return ""


def extract_next_tools(next_text: str) -> list[str]:
    """
    Detect tool names appearing in the NEXT section.
    """

    detected = []

    lower = next_text.lower()

    for tool in KNOWN_TOOLS:

        if tool.lower() in lower:
            detected.append(tool)

    return sorted(set(detected))


def build_node(chunk: dict) -> dict:
    text = chunk.get("text", "")

    if chunk["rid"] == "RID:TOOL.QUALITY.INTERPRETATION":
        print("=" * 80)
        print(text)
        print("=" * 80)

    next_text = extract_section(text, "NEXT")

    return {

        "chunk_id": chunk.get("chunk_id", ""),

        "rid": chunk.get("rid", ""),

        "tool": chunk.get("tool", ""),

        "topic": chunk.get("topic", ""),

        "intents": split_list(chunk.get("intents", "")),

        "prereqs": extract_section(text, "PREREQS"),

        "inputs": extract_section(text, "INPUTS"),

        "output": extract_section(text, "OUTPUT"),

        "when_to_use": extract_section(text, "WHEN_TO_USE"),

        "pitfalls": extract_section(text, "PITFALLS"),

        "interpretation": extract_section(text, "INTERPRETATION"),

        "validation": extract_section(text, "VALIDATION"),

        "next_text": next_text,

        "next_tools": extract_next_tools(next_text),

        "examples": extract_section(text, "EXAMPLES"),

        "text": text

    }


def main():

    knowledge_graph = {}

    total_read = 0
    duplicates = 0

    with open(INPUT_FILE, "r", encoding="utf-8") as file:

        for line in file:

            total_read += 1

            chunk = json.loads(line)

            node = build_node(chunk)

            chunk_id = node["chunk_id"]

            if chunk_id in knowledge_graph:

                duplicates += 1
                print(f"DUPLICATE: {chunk_id}")

            knowledge_graph[chunk_id] = node

    print("=" * 60)
    print(f"Chunks read     : {total_read}")
    print(f"Unique chunk_ids: {len(knowledge_graph)}")
    print(f"Duplicates      : {duplicates}")
    print("=" * 60)

    print("First 10 chunk_ids:")

    for i, key in enumerate(knowledge_graph.keys()):

        print(key)

        if i == 9:
            break

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            knowledge_graph,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("=" * 60)
    print("Statistics")
    print("Intents       :", sum(bool(v["intents"]) for v in knowledge_graph.values()))
    print("Prereqs       :", sum(bool(v["prereqs"]) for v in knowledge_graph.values()))
    print("Inputs        :", sum(bool(v["inputs"]) for v in knowledge_graph.values()))
    print("Output        :", sum(bool(v["output"]) for v in knowledge_graph.values()))
    print("Interpretation:", sum(bool(v["interpretation"]) for v in knowledge_graph.values()))
    print("Validation    :", sum(bool(v["validation"]) for v in knowledge_graph.values()))
    print("Next text     :", sum(bool(v["next_text"]) for v in knowledge_graph.values()))
    print("Next tools    :", sum(bool(v["next_tools"]) for v in knowledge_graph.values()))
    print("Pitfalls      :", sum(bool(v["pitfalls"]) for v in knowledge_graph.values()))
    print("=" * 60)

    print("Knowledge graph successfully created")
    print(f"Nodes : {len(knowledge_graph)}")
    print(f"Output: {OUTPUT_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()