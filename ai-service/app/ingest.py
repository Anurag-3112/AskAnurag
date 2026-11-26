from pathlib import Path
from pypdf import PdfReader


def load_pdf(path: str) -> list[dict]:

    reader = PdfReader(path)

    documents = []

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):

        text = page.extract_text()

        if not text:
            continue

        documents.append({
            "text": text.strip(),

            "metadata": {
                "source": Path(path).name,
                "page": page_number,
                "type": "resume"
            }
        })

    return documents


def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 150
) -> list[str]:

    if not text.strip():
        return []

    chunks = []

    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        next_start = end - overlap
        start = next_start if next_start > start else end

    return chunks


def create_chunks(
    documents: list[dict]
) -> list[dict]:

    all_chunks = []

    for document in documents:

        chunks = chunk_text(
            document["text"]
        )

        for chunk_index, chunk in enumerate(chunks):

            all_chunks.append({
                "text": chunk,

                "metadata": {
                    **document["metadata"],
                    "chunk_index": chunk_index
                }
            })

    return all_chunks