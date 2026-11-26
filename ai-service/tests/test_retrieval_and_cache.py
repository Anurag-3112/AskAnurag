import unittest
from unittest.mock import patch

from redis.exceptions import ConnectionError as RedisConnectionError

from app.cache.redis_cache import RedisCache
from app.rag.hybrid_retriever import HybridRetriever
from app.rag.keyword_retriever import KeywordRetriever


class MockVectorRetriever:
    def __init__(self, results):
        self._results = results

    def retrieve(self, query: str, limit: int = 10):
        return {
            "results": self._results[:limit],
            "retrieval_latency_ms": 5.0,
        }


class TestRetrievalAndCache(unittest.TestCase):
    def test_keyword_retriever_returns_normalized_dict(self):
        chunks = [
            {
                "text": "ReadyBuy uses RabbitMQ for asynchronous order events.",
                "metadata": {"source": "readybuy.md", "section": "RabbitMQ", "chunk_index": 0},
            },
            {
                "text": "MediCare manages doctor appointments and prescriptions.",
                "metadata": {"source": "medicare.md", "section": "Overview", "chunk_index": 0},
            },
            {
                "text": "StudyWithMe organizes university notes and PYQs.",
                "metadata": {"source": "studywithme.md", "section": "Overview", "chunk_index": 0},
            },
        ]
        retriever = KeywordRetriever(chunks=chunks)
        output = retriever.retrieve("RabbitMQ asynchronous", limit=3)

        self.assertIn("results", output)
        self.assertIn("retrieval_latency_ms", output)
        self.assertEqual(len(output["results"]), 1)
        self.assertEqual(output["results"][0]["metadata"]["source"], "readybuy.md")

    def test_hybrid_retriever_rrf_fuses_and_deduplicates(self):
        shared_chunk = {
            "text": "ReadyBuy uses Redis cache-aside caching.",
            "metadata": {
                "source": "readybuy.md",
                "source_path": "projects/readybuy.md",
                "section": "Redis",
                "chunk_index": 1,
            },
        }
        other_chunk = {
            "text": "MediCare uses MongoDB.",
            "metadata": {
                "source": "medicare.md",
                "source_path": "projects/medicare.md",
                "section": "Database",
                "chunk_index": 0,
            },
        }
        third_chunk = {
            "text": "StudyWithMe uses Cloudinary for PDFs.",
            "metadata": {
                "source": "studywithme.md",
                "source_path": "projects/studywithme.md",
                "section": "Storage",
                "chunk_index": 0,
            },
        }

        vector_ret = MockVectorRetriever(
            [
                {"score": 0.70, **other_chunk},
                {"score": 0.68, **shared_chunk},
            ]
        )
        keyword_ret = KeywordRetriever(chunks=[shared_chunk, other_chunk, third_chunk])
        hybrid = HybridRetriever(vector_retriever=vector_ret, keyword_retriever=keyword_ret)

        output = hybrid.retrieve("Redis caching", limit=3)
        results = output["results"]
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["metadata"]["source"], "readybuy.md")

    def test_hybrid_retriever_respects_semantic_refusal_gate(self):
        chunks = [
            {
                "text": "Anurag Kumar built ReadyBuy.",
                "metadata": {"source": "readybuy.md", "section": "Overview", "chunk_index": 0},
            }
        ]
        hybrid = HybridRetriever(
            vector_retriever=MockVectorRetriever([]),
            keyword_retriever=KeywordRetriever(chunks=chunks),
            require_semantic_match=True,
        )
        output = hybrid.retrieve("Did Anurag intern at Google?", limit=3)
        self.assertEqual(output["results"], [])

    def test_redis_cache_normalization_and_error_safety(self):
        cache = RedisCache()
        self.assertEqual(
            cache.make_key("  Tell   Me About ReadyBuy "),
            cache.make_key("tell me about readybuy"),
        )

        with patch.object(cache.client, "get", side_effect=RedisConnectionError("down")):
            self.assertIsNone(cache.get("hello"))

        with patch.object(cache.client, "setex", side_effect=RedisConnectionError("down")):
            self.assertFalse(cache.set("hello", {"answer": "hi"}))


if __name__ == "__main__":
    unittest.main()
