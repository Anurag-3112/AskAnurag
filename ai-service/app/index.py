from pathlib import Path

from app.ingest import (
    load_pdf,
    create_chunks
)

from app.rag.embeddings import EmbeddingService
from app.vector_store import VectorStore


RESUME_PATH = str(
    Path(__file__).resolve().parents[2]
    / "knowledge"
    / "resume"
    / "Anurag Kumar.pdf"
)


def index_resume():

    print("Loading resume...")

    documents = load_pdf(
        RESUME_PATH
    )

    print(
        f"Loaded {len(documents)} pages"
    )

    chunks = create_chunks(
        documents
    )

    print(
        f"Created {len(chunks)} chunks"
    )

    # Add richer metadata to every resume chunk
    for chunk in chunks:

        chunk["metadata"].update({
            "document_type": "resume",
            "owner": "Anurag Kumar"
        })

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    print("Generating embeddings...")

    embedding_service = EmbeddingService()

    embeddings = (
        embedding_service.embed_documents(texts)
    )

    vector_size = len(
        embeddings[0]
    )

    print(
        f"Embedding dimension: {vector_size}"
    )

    vector_store = VectorStore()

    vector_store.create_collection(
        vector_size
    )

    vector_store.add_documents(
        chunks,
        embeddings
    )

    print(
        "Resume indexed successfully."
    )


if __name__ == "__main__":
    index_resume()