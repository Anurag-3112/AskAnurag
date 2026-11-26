
from collections import Counter
from hashlib import sha256
import json

from app.vector_store import VectorStore
from app.rag.embeddings import EmbeddingService


store = VectorStore()

# 1. Inspect every stored point.
all_points = []
offset = None

while True:
    points, next_offset = store.client.scroll(
        collection_name=store.collection_name,
        limit=100,
        offset=offset,
        with_payload=True,
        with_vectors=True,
    )

    all_points.extend(points)

    if next_offset is None:
        break

    offset = next_offset

print("\n========== COLLECTION SUMMARY ==========")
print("Total points:", len(all_points))

id_types = Counter(type(p.id).__name__ for p in all_points)
print("ID types:", dict(id_types))

missing_counts = Counter()
text_hashes = Counter()
vector_hashes = Counter()
source_counts = Counter()

for point in all_points:
    payload = point.payload or {}

    for key in [
        "source",
        "source_path",
        "document_type",
        "section",
        "chunk_index",
    ]:
        if payload.get(key) is None:
            missing_counts[key] += 1

    source_counts[payload.get("source", "UNKNOWN")] += 1

    content = payload.get("text", "").strip()
    if content:
        text_hashes[sha256(content.encode("utf-8")).hexdigest()] += 1

    vector = point.vector
    if isinstance(vector, list):
        vector_key = json.dumps(
            [round(value, 6) for value in vector]
        )
        vector_hashes[sha256(vector_key.encode()).hexdigest()] += 1

print("\nMissing metadata:", dict(missing_counts))
print("\nPoints per source:")
for source, count in source_counts.most_common():
    print(f"{source}: {count}")

print("\nDuplicate text groups:",
      sum(1 for count in text_hashes.values() if count > 1))

print("Duplicate vector groups:",
      sum(1 for count in vector_hashes.values() if count > 1))


# 2. Reproduce the introduction query.
print("\n========== INTRODUCTION RETRIEVAL ==========")

embedding_service = EmbeddingService()

query = "Introduce yourself"
query_vector = embedding_service.embed_query(query)

results = store.search(query_vector=query_vector, limit=10)

for index, point in enumerate(results, 1):
    payload = point.payload or {}

    print(f"\n--- Result {index} ---")
    print("ID:", point.id)
    print("Score:", repr(point.score))
    print("Source:", payload.get("source"))
    print("Source path:", payload.get("source_path"))
    print("Document type:", payload.get("document_type"))
    print("Section:", payload.get("section"))
    print("Chunk index:", payload.get("chunk_index"))
    print("Text:", (payload.get("text") or "")[:400])
