from sentence_transformers import SentenceTransformer
import json
import sqlite3
from tqdm import tqdm

model = SentenceTransformer("all-MiniLM-L6-v2")

conn = sqlite3.connect("index/vector_index.db")
c = conn.cursor()

c.execute("DROP TABLE IF EXISTS chunks")

c.execute("""
CREATE TABLE chunks (
    id TEXT PRIMARY KEY,
    text TEXT,
    embedding BLOB
)
""")

count = 0

with open("index/chunks2.jsonl", "r", encoding="utf-8") as f:
    lines = f.readlines()

    for line in tqdm(lines, desc="Building index"):

        chunk = json.loads(line)
        emb = model.encode(chunk["text"]).tobytes()

        c.execute(
            "INSERT INTO chunks VALUES (?,?,?)",
            (chunk["chunk_id"], chunk["text"], emb)
        )

        count += 1

conn.commit()
conn.close()

print(f"\n✅ Indexed {count} chunks successfully")

