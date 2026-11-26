import sys
from pathlib import Path

AI_SERVICE_DIR = Path(__file__).resolve().parents[1]
if str(AI_SERVICE_DIR) not in sys.path:
    sys.path.insert(0, str(AI_SERVICE_DIR))

from app.services.markdown_parser import create_markdown_chunks

BASE_DIR = Path(__file__).resolve().parents[2]

FILE_PATH = BASE_DIR / "knowledge" / "projects" / "readybuy.md"


def main():

    chunks = create_markdown_chunks(FILE_PATH)

    print()
    print("=" * 70)
    print(f"TOTAL CHUNKS: {len(chunks)}")
    print("=" * 70)

    for index, chunk in enumerate(chunks, start=1):

        metadata = chunk["metadata"]

        print()
        print(f"CHUNK #{index}")
        print("-" * 70)

        print("Source:", metadata.get("source"))
        print("Type:", metadata.get("document_type"))
        print("Project:", metadata.get("project"))
        print("Section:", metadata.get("section"))
        print("Chunk index:", metadata.get("chunk_index"))

        print()
        print("TEXT:")
        print(chunk["text"][:500])

        print()
        print("=" * 70)


if __name__ == "__main__":
    main()