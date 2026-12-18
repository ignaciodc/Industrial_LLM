import pdfplumber
import re
import json
from pathlib import Path

PDF_PATH = "data/handbook.pdf"
OUTPUT_PATH = "index/chunks2.jsonl"

CHUNK_SIZE = 350
CHUNK_OVERLAP = 80


def clean_text(text: str) -> str:
    """
    Clean PDF text while preserving its logical structure.
    """

    text = text.replace("\x0c", "\n")
    text = text.replace("\r", "")

    # eliminar espacios repetidos
    text = re.sub(r"[ \t]+", " ", text)

    # eliminar espacios al final de línea
    text = re.sub(r" *\n *", "\n", text)

    # máximo dos líneas en blanco
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def extract_pdf_text(pdf_path):

    print(" Extracting text from PDF...")

    pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):

            text = page.extract_text()

            if text:
                pages.append(text)

    full_text = "\n".join(pages)

    print(f"✅ Extracted {len(full_text)} characters CLEAN_TEXT")

    return clean_text(full_text)


def split_rid_sections(text):

    print(" Detecting RID sections...")

    # Cada bloque empieza en "RID:" al comienzo de una línea
    pattern = r"(?ms)^RID:[A-Z0-9._]+.*?(?=^RID:[A-Z0-9._]+|\Z)"

    matches = re.finditer(pattern, text)

    sections = []

    for match in matches:

        block = match.group(0).strip()

        if not block:
            continue

        rid_match = re.search(
            r"^RID:[A-Z0-9._]+",
            block,
            flags=re.MULTILINE
        )

        if not rid_match:
            continue

        tool_match = re.search(
            r"TOOL:\s*([^\n|]+)",
            block
        )

        topic_match = re.search(
            r"TOPIC:\s*([A-Z0-9_]+)",
            block
        )

        intents_match = re.search(
            r"INTENTS:\s*(.*?)(?=\n[A-Z_][A-Z_ ]*:|\Z)",
            block,
            flags=re.DOTALL
        )
        if (
            "TOOL:" not in block
            or "TOPIC:" not in block
        ):
            continue

        sections.append(
            {
                "rid": rid_match.group(0),
                "tool": tool_match.group(1).strip() if tool_match else "",
                "topic": topic_match.group(1).strip() if topic_match else "",
                "intents": " ".join(intents_match.group(1).split())
                if intents_match else "",
                "text": block,
            }
        )

    print(f"✅ Found {len(sections)} RID sections")

    return sections


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        start += chunk_size - overlap

    return [text]


def build_chunks(sections):

    print(" Creating chunks...")

    chunks = []

    for section in sections:

        chunks.append({

            "rid": section["rid"],

            "tool": section["tool"],

            "topic": section["topic"],

            "intents": section["intents"],

            "chunk_id": f"{section['rid']}_0",

            "text": section["text"]

        })

    print(f"✅ Created {len(chunks)} chunks")

    return chunks


def save_chunks(chunks, path):

    Path(path).parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:

        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    print(f" Saved to {path}")


def main():

    text = extract_pdf_text(PDF_PATH)

    for m in re.finditer(r"^RID:", text, flags=re.MULTILINE):
        start = m.start()
        print("=" * 60)
        print(text[start:start+250])

    sections = split_rid_sections(text)

    chunks = build_chunks(sections)

    save_chunks(chunks, OUTPUT_PATH)
    INPUT_FILE = "index/chunks2.jsonl"
    with open(INPUT_FILE, encoding="utf-8") as f:
        print(sum(1 for _ in f))


if __name__ == "__main__":
    main()