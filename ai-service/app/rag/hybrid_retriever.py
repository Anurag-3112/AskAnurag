# app/rag/hybrid_retriever.py

from collections import defaultdict
import time


class HybridRetriever:
    def __init__(
        self,
        vector_retriever,
        keyword_retriever,
        rrf_k: int = 60,
        require_semantic_match: bool = True,
    ):
        self.vector_retriever = vector_retriever
        self.keyword_retriever = keyword_retriever
        self.rrf_k = rrf_k
        self.require_semantic_match = require_semantic_match

    def retrieve(
        self,
        query: str,
        limit: int = 10,
    ) -> dict:
        start = time.perf_counter()
        candidate_limit = max(limit * 3, 10)

        # -----------------------------
        # Vector search
        # -----------------------------
        vector_output = self.vector_retriever.retrieve(
            query,
            limit=candidate_limit,
        )
        vector_results = vector_output.get("results", [])

        if self.require_semantic_match and not vector_results:
            retrieval_latency = (time.perf_counter() - start) * 1000
            return {
                "results": [],
                "retrieval_latency_ms": round(retrieval_latency, 2),
            }

        # -----------------------------
        # BM25 search
        # -----------------------------
        keyword_output = self.keyword_retriever.retrieve(
            query,
            limit=candidate_limit,
        )
        keyword_results = keyword_output.get("results", [])

        scores = defaultdict(float)
        entries = {}

        # -----------------------------
        # Vector RRF scores
        # -----------------------------
        for rank, result in enumerate(vector_results, start=1):
            result_id = self._result_id(result)
            scores[result_id] += 1 / (self.rrf_k + rank)
            entries[result_id] = result

        # -----------------------------
        # Keyword RRF scores
        # -----------------------------
        for rank, result in enumerate(keyword_results, start=1):
            result_id = self._result_id(result)
            scores[result_id] += 1 / (self.rrf_k + rank)
            if result_id not in entries:
                entries[result_id] = result

        # -----------------------------
        # Combined ranking
        # -----------------------------
        ranked_ids = sorted(
            scores,
            key=scores.get,
            reverse=True,
        )

        final_results = []
        for result_id in ranked_ids[:limit]:
            entry = entries[result_id]
            final_results.append(
                {
                    "score": round(scores[result_id], 6),
                    "text": entry.get("text", ""),
                    "metadata": dict(entry.get("metadata", {})),
                }
            )

        retrieval_latency = (time.perf_counter() - start) * 1000

        return {
            "results": final_results,
            "retrieval_latency_ms": round(retrieval_latency, 2),
        }

    @staticmethod
    def _result_id(result: dict):
        metadata = result.get("metadata") or {}
        # Use chunk identity fields shared by both vector and BM25 results.
        return (
            metadata.get("source_path") or metadata.get("source"),
            metadata.get("section"),
            metadata.get("page"),
            metadata.get("chunk_index"),
            result.get("text", ""),
        )