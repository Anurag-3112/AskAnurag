# app/rag/keyword_retriever.py

import re
import time

from rank_bm25 import BM25Okapi


class KeywordRetriever:
    def __init__(self, chunks=None):
        self.chunks = chunks or []

        self.tokenized_corpus = [
            self._tokenize(
                chunk["text"]
            )
            for chunk in self.chunks
        ]

        self.bm25 = (
            BM25Okapi(self.tokenized_corpus)
            if self.tokenized_corpus
            else None
        )

    @staticmethod
    def _tokenize(text):
        return re.findall(
            r"\b\w+\b",
            text.lower()
        )

    def retrieve(
        self,
        query,
        limit=10
    ):
        start = time.perf_counter()

        if self.bm25 is None:
            return {
                "results": [],
                "retrieval_latency_ms": 0.0,
            }

        query_tokens = self._tokenize(
            query
        )

        if not query_tokens:
            return {
                "results": [],
                "retrieval_latency_ms": 0.0,
            }

        scores = self.bm25.get_scores(
            query_tokens
        )

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda index: scores[index],
            reverse=True
        )

        results = []

        for index in ranked_indices:

            score = float(
                scores[index]
            )

            # Don't return chunks with no
            # keyword/BM25 match.
            if score <= 0:
                continue

            chunk = self.chunks[index]

            results.append(
                {
                    "score": round(score, 4),
                    "text": chunk["text"],
                    "metadata": dict(chunk.get("metadata", {})),
                }
            )

            if len(results) >= limit:
                break

        retrieval_latency = (time.perf_counter() - start) * 1000

        return {
            "results": results,
            "retrieval_latency_ms": round(retrieval_latency, 2),
        }