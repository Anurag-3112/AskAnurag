"""Index all Markdown knowledge files and the PDF resume into Qdrant.

Run from ai-service:
    python -m app.ingestion.index_knowledge          # safe upsert
    python -m app.ingestion.index_knowledge --rebuild  # destructive clean rebuild
    python -m app.ingestion.index_knowledge --dry-run  # list planned inputs only
"""

import argparse
from pathlib import Path
from typing import Optional

from app.ingest import create_chunks, load_pdf
from app.ingestion.markdown import build_embedding_text, load_markdown
from app.rag.embeddings import EmbeddingService
from app.vector_store import VectorStore


# Resolve relative to this file, not the shell's current working directory.
# Structure: project-root/ai-service/app/ingestion/index_knowledge.py
PROJECT_ROOT = Path(__file__).resolve().parents[3]
KNOWLEDGE_PATH = PROJECT_ROOT / "knowledge"
RESUME_PATH = KNOWLEDGE_PATH / "resume" / "Anurag Kumar.pdf"


def get_document_type(file_path: Path) -> str:
    folder = file_path.parent.name.lower()
    return {
        "projects": "project",
        "profile": "profile",
        "about": "about",
        "interview": "interview",
        "skills": "skills",
        "resume": "resume",
    }.get(folder, "knowledge")


def get_project_name(file_path: Path) -> Optional[str]:
    if file_path.parent.name.lower() != "projects":
        return None
    return file_path.stem.replace("_", " ").replace("-", " ").title()


def load_all_chunks() -> list[dict]:
    if not KNOWLEDGE_PATH.is_dir():
        raise FileNotFoundError(f"Knowledge directory not found: {KNOWLEDGE_PATH}")

    markdown_files = sorted(
        p for p in KNOWLEDGE_PATH.rglob("*.md")
        if p.relative_to(KNOWLEDGE_PATH).as_posix() != "interview/evaluation.md"
    )
    pdf_files = sorted(KNOWLEDGE_PATH.rglob("*.pdf"))
    print(f"Found {len(markdown_files)} Markdown files and {len(pdf_files)} PDF files.")

    all_chunks: list[dict] = []

    for file_path in markdown_files:
        relative_path = file_path.relative_to(KNOWLEDGE_PATH).as_posix()
        project = get_project_name(file_path)
        print(f"Reading Markdown: {relative_path}")

        chunks = load_markdown(str(file_path), project=project)
        for chunk in chunks:
            metadata = chunk["metadata"]
            metadata.update(
                {
                    "source": file_path.name,
                    "source_path": relative_path,
                    "document_type": get_document_type(file_path),
                    "document_title": project or file_path.stem.replace("_", " ").title(),
                    "owner": "Anurag Kumar",
                }
            )
            if project:
                metadata["project"] = project
        all_chunks.extend(chunks)

    for file_path in pdf_files:
        relative_path = file_path.relative_to(KNOWLEDGE_PATH).as_posix()
        print(f"Reading PDF: {relative_path}")

        pages = load_pdf(str(file_path))
        pdf_chunks = create_chunks(pages)
        for chunk in pdf_chunks:
            metadata = chunk["metadata"]
            page = metadata.get("page")
            metadata.update(
                {
                    "source": file_path.name,
                    "source_path": relative_path,
                    "document_type": "resume",
                    "document_title": file_path.stem,
                    "section": f"Resume page {page}" if page else "Resume",
                    "parent_section": None,
                    "owner": "Anurag Kumar",
                }
            )
        all_chunks.extend(pdf_chunks)

    return all_chunks


def index_knowledge(rebuild: bool = False, dry_run: bool = False) -> None:
    chunks = load_all_chunks()
    print(f"Prepared {len(chunks)} chunks in total.")

    if dry_run:
        print("Dry run: Qdrant was not changed and no embeddings were generated.")
        return

    if not chunks:
        raise RuntimeError("No chunks were extracted; refusing to modify Qdrant.")

    vector_store = VectorStore()
    if rebuild:
        print("WARNING: --rebuild will delete the existing Qdrant collection.")
        vector_store.delete_collection()

    embedding_service = EmbeddingService()

    # Create the collection before the first upsert. Existing collections are
    # preserved for normal runs; deterministic IDs make repeat upserts safe.
    embedding_texts = [build_embedding_text(chunk) for chunk in chunks]
    embeddings = embedding_service.embed_documents(embedding_texts)

    if len(embeddings) != len(chunks):
        raise RuntimeError(
            f"Embedding count mismatch: {len(embeddings)} embeddings for {len(chunks)} chunks."
        )
    if not embeddings or not embeddings[0]:
        raise RuntimeError("Embedding service returned no usable vectors.")

    vector_store.create_collection(vector_size=len(embeddings[0]))
    vector_store.add_documents(chunks, embeddings)

    print("\nIndexing completed successfully.")
    print(f"Markdown + PDF chunks indexed: {len(chunks)}")
    print(f"Collection: {vector_store.collection_name}")
    print(f"Knowledge directory: {KNOWLEDGE_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Index AskAnurag knowledge sources.")
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Delete and recreate the configured Qdrant collection before indexing.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Discover and count source chunks without changing Qdrant.",
    )
    args = parser.parse_args()
    index_knowledge(rebuild=args.rebuild, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
