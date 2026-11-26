import time
from typing import Optional

from app.config import settings
from app.rag.embeddings import EmbeddingService
from app.vector_store import VectorStore


class Retriever:
    def __init__(self, similarity_threshold: Optional[float] = None):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.similarity_threshold = (
            settings.SIMILARITY_THRESHOLD
            if similarity_threshold is None
            else similarity_threshold
        )

    def retrieve(self, query: str, limit: int = 3):
        """Retrieve relevant chunks and retain document/page provenance."""
        start = time.perf_counter()
        query_vector = self.embedding_service.embed_query(query)
        results = self.vector_store.search(query_vector=query_vector, limit=limit)
        retrieval_latency = (time.perf_counter() - start) * 1000

        relevant_results = []
        for result in results:
            if result.score < self.similarity_threshold:
                continue

            payload = result.payload or {}
            relevant_results.append(
                {
                    "score": round(result.score, 4),
                    "text": payload.get("text", ""),
                    "metadata": {
                        "source": payload.get("source"),
                        "source_path": payload.get("source_path"),
                        "page": payload.get("page"),
                        "project": payload.get("project"),
                        "document_type": payload.get("document_type"),
                        "document_title": payload.get("document_title"),
                        "section": payload.get("section"),
                        "parent_section": payload.get("parent_section"),
                        "owner": payload.get("owner"),
                        "chunk_index": payload.get("chunk_index"),
                    },
                }
            )

        return {
            "results": relevant_results,
            "retrieval_latency_ms": round(retrieval_latency, 2),
        }
