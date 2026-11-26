import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.rag.generator import Generator
from app.rag.pipeline import RAGPipeline


class FakeRetriever:
    def __init__(self, results):
        self._results = results

    def retrieve(self, query: str, limit: int = 3):
        return {
            "results": self._results[:limit],
            "retrieval_latency_ms": 12.34,
        }


class FakeGenerator:
    def __init__(self, answer: str = "ReadyBuy uses Redis and RabbitMQ."):
        self.answer = answer
        self.calls = []

    def generate(self, question: str, context: str) -> str:
        self.calls.append((question, context))
        return self.answer


class TestRAGPipelineAndAPI(unittest.TestCase):
    def test_pipeline_forwards_source_metadata_and_debug(self):
        fake_results = [
            {
                "score": 0.8912,
                "text": "ReadyBuy uses Redis for cache-aside caching.",
                "metadata": {
                    "source": "readybuy.md",
                    "document_type": "project",
                    "project": "ReadyBuy",
                    "document_title": "ReadyBuy",
                    "section": "Redis",
                    "parent_section": "ReadyBuy Architecture",
                    "owner": "Anurag Kumar",
                    "page": 2,
                    "chunk_index": 4,
                },
            }
        ]
        pipeline = RAGPipeline(
            retriever=FakeRetriever(fake_results),
            generator=FakeGenerator(),
        )

        result = pipeline.ask("How is Redis used?", developer_mode=True)

        self.assertEqual(result["answer"], "ReadyBuy uses Redis and RabbitMQ.")
        self.assertEqual(len(result["sources"]), 1)
        src = result["sources"][0]
        self.assertEqual(src["document_title"], "ReadyBuy")
        self.assertEqual(src["parent_section"], "ReadyBuy Architecture")
        self.assertEqual(src["chunk_index"], 4)
        self.assertEqual(src["page"], 2)
        self.assertIn("latency_ms", result["debug"])
        self.assertEqual(result["debug"]["latency_ms"]["retrieval"], 12.34)

    def test_pipeline_refuses_when_no_chunks_found(self):
        gen = FakeGenerator()
        pipeline = RAGPipeline(
            retriever=FakeRetriever([]),
            generator=gen,
        )

        result = pipeline.ask("What is Anurag's favorite movie?", developer_mode=True)

        self.assertIn("don't have enough information", result["answer"])
        self.assertEqual(result["sources"], [])
        self.assertEqual(gen.calls, [])
        self.assertEqual(result["debug"]["retrieved_chunks"], [])

    def test_api_chat_respects_developer_mode_and_preserves_source_fields(self):
        fake_results = [
            {
                "score": 0.85,
                "text": "VIT Bhopal B.Tech CSE",
                "metadata": {
                    "source": "Anurag Kumar.pdf",
                    "document_type": "resume",
                    "project": None,
                    "document_title": "Anurag Kumar",
                    "section": "Resume page 1",
                    "parent_section": None,
                    "owner": "Anurag Kumar",
                    "page": 1,
                    "chunk_index": 0,
                },
            }
        ]
        pipeline = RAGPipeline(
            retriever=FakeRetriever(fake_results),
            generator=FakeGenerator("I study at VIT Bhopal."),
        )

        client = TestClient(app)
        with patch("app.api.routes.get_rag_pipeline", return_value=pipeline):
            resp = client.post(
                "/api/v1/chat",
                json={"message": "Where do you study?", "developer_mode": True},
            )

        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertEqual(body["answer"], "I study at VIT Bhopal.")
        self.assertIsNotNone(body["debug"])
        self.assertEqual(body["sources"][0]["document_title"], "Anurag Kumar")
        self.assertEqual(body["sources"][0]["chunk_index"], 0)
        self.assertEqual(body["sources"][0]["page"], 1)

    def test_api_chat_rejects_blank_message(self):
        client = TestClient(app)
        resp = client.post("/api/v1/chat", json={"message": "   "})
        self.assertEqual(resp.status_code, 422)

    def test_api_chat_returns_429_on_gemini_quota_exhaustion(self):
        class QuotaGenerator:
            def generate(self, question: str, context: str) -> str:
                raise RuntimeError("429 RESOURCE_EXHAUSTED: quota exceeded")

        pipeline = RAGPipeline(
            retriever=FakeRetriever(
                [
                    {
                        "score": 0.9,
                        "text": "ReadyBuy details",
                        "metadata": {"source": "readybuy.md"},
                    }
                ]
            ),
            generator=QuotaGenerator(),
        )
        client = TestClient(app)
        with patch("app.api.routes.get_rag_pipeline", return_value=pipeline):
            resp = client.post("/api/v1/chat", json={"message": "Tell me about ReadyBuy"})
        self.assertEqual(resp.status_code, 429)
        self.assertIn("quota", resp.json()["detail"].lower())

    def test_api_chat_returns_503_on_gemini_unavailable(self):
        class UnavailableGenerator:
            def generate(self, question: str, context: str) -> str:
                raise RuntimeError("503 UNAVAILABLE: high demand")

        pipeline = RAGPipeline(
            retriever=FakeRetriever(
                [
                    {
                        "score": 0.9,
                        "text": "ReadyBuy details",
                        "metadata": {"source": "readybuy.md"},
                    }
                ]
            ),
            generator=UnavailableGenerator(),
        )
        client = TestClient(app)
        with patch("app.api.routes.get_rag_pipeline", return_value=pipeline):
            resp = client.post("/api/v1/chat", json={"message": "Tell me about ReadyBuy"})
        self.assertEqual(resp.status_code, 503)
        self.assertIn("high demand", resp.json()["detail"].lower())

    def test_generator_falls_back_on_503_and_504(self):
        calls = []

        class FakeResponse:
            text = "Fallback answer from gemini-3.1-flash-lite."

        class FakeModels:
            def generate_content(self, model, contents):
                calls.append(model)
                if model == "gemini-3.6-flash":
                    raise RuntimeError("503 UNAVAILABLE")
                if model == "gemini-3.5-flash":
                    raise RuntimeError("504 DEADLINE_EXCEEDED")
                return FakeResponse()

        class FakeClient:
            models = FakeModels()

        gen = Generator(
            model="gemini-3.6-flash",
            fallback_models=["gemini-3.5-flash", "gemini-3.1-flash-lite"],
            client=FakeClient(),
        )
        answer = gen.generate("Tell me about ReadyBuy", "ReadyBuy context")

        self.assertEqual(answer, "Fallback answer from gemini-3.1-flash-lite.")
        self.assertEqual(gen.last_model_used, "gemini-3.1-flash-lite")
        self.assertEqual(calls, ["gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.1-flash-lite"])


if __name__ == "__main__":
    unittest.main()
