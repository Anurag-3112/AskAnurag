
from collections import Counter
from app.vector_store import VectorStore
from app.config import settings


def main():
    store = VectorStore()

    records = []
    offset = None

    while True:
        batch, offset = store.client.scroll(
            collection_name=settings.QDRANT_COLLECTION,
            limit=100,
            offset=offset,
            with_payload=True,
            with_vectors=False
        )

        records.extend(batch)

        if offset is None:
            break

    print("Total records:", len(records))

    # Identify exact duplicate text.
    text_counts = Counter(
        (record.payload or {}).get("text", "").strip()
        for record in records
    )

    print("\nExact duplicate text:")
    for text, count in text_counts.most_common(15):
        if count > 1:
            print(f"\nOccurrences: {count}")
            print("Text:", text[:200])

    # Identify placeholder content.
    print("\nPlaceholder records:")

    for record in records:
        payload = record.payload or {}
        content = payload.get("text", "")

        if "YOU WILL ADD" in content.upper():
            print({
                "id": str(record.id),
                "source": payload.get("source"),
                "section": payload.get("section"),
                "text": content[:150]
            })


if __name__ == "__main__":
    main()
