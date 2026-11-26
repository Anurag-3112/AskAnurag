import time

from app.config import settings
from app.rag.generator import Generator
from app.rag.retriever import Retriever


class RAGPipeline:

    def __init__(self, retriever=None, generator=None):
        self.retriever = retriever or Retriever()
        self.generator = generator or Generator()

    def ask(
        self,
        question: str,
        developer_mode: bool = False
    ):
        """
        End-to-end RAG pipeline.

        Flow:

        User Question
            ↓
        Embedding
            ↓
        Qdrant Retrieval
            ↓
        Similarity Filtering
            ↓
        Context Construction
            ↓
        Gemini
            ↓
        Answer + Sources
        """

        total_start = time.perf_counter()

        # ============================================
        # Retrieval
        # ============================================

        retrieval_output = self.retriever.retrieve(
            query=question,
            limit=settings.RETRIEVAL_LIMIT
        )

        results = retrieval_output["results"]

        retrieval_ms = retrieval_output[
            "retrieval_latency_ms"
        ]

        # ============================================
        # Unsupported Question
        # ============================================

        if len(results) == 0:

            total_ms = (
                time.perf_counter()
                - total_start
            ) * 1000

            response = {
                "answer": (
                    "I don't have enough information "
                    "in my knowledge base to answer "
                    "that question."
                ),
                "sources": []
            }

            if developer_mode:

                response["debug"] = {
                    "query": question,
                    "embedding_model":
                        settings.EMBEDDING_MODEL,
                    "vector_db": "Qdrant",
                    "top_k":
                        settings.RETRIEVAL_LIMIT,
                    "retrieved_chunks": [],
                    "generation_model":
                        "Gemini",
                    "latency_ms": {
                        "retrieval":
                            retrieval_ms,
                        "generation": 0.0,
                        "total":
                            round(
                                total_ms,
                                2
                            )
                    }
                }

            return response

        # ============================================
        # Build Context
        # ============================================

        contexts = []

        sources = []

        for result in results:

            metadata = result["metadata"]

            contexts.append(
                result["text"]
            )

            sources.append(
                {
                    "source":
                        metadata.get(
                            "source"
                        ),

                    "document_type":
                        metadata.get(
                            "document_type"
                        ),

                    "project":
                        metadata.get(
                            "project"
                        ),

                    "document_title":
                        metadata.get(
                            "document_title"
                        ),

                    "section":
                        metadata.get(
                            "section"
                        ),

                    "parent_section":
                        metadata.get(
                            "parent_section"
                        ),

                    "owner":
                        metadata.get(
                            "owner"
                        ),

                    "page":
                        metadata.get(
                            "page"
                        ),

                    "chunk_index":
                        metadata.get(
                            "chunk_index"
                        ),

                    "score":
                        result["score"],

                    "excerpt":
                        result["text"][:250]
                }
            )

        context = "\n\n---\n\n".join(
            contexts
        )

        # ============================================
        # Generation
        # ============================================

        generation_start = (
            time.perf_counter()
        )

        answer = self.generator.generate(
            question=question,
            context=context
        )

        generation_ms = (
            time.perf_counter()
            - generation_start
        ) * 1000

        # ============================================
        # Total Latency
        # ============================================

        total_ms = (
            time.perf_counter()
            - total_start
        ) * 1000

        response = {
            "answer": answer,
            "sources": sources
        }

        # ============================================
        # Developer Mode
        # ============================================

        if developer_mode:

            response["debug"] = {

                "query": question,

                "embedding_model":
                    settings.EMBEDDING_MODEL,

                "vector_db":
                    "Qdrant",

                "generation_model":
                    getattr(
                        self.generator,
                        "last_model_used",
                        "Gemini",
                    ),

                "top_k":
                    settings.RETRIEVAL_LIMIT,

                "retrieved_chunks": [

                    {
                        "project":
                            src["project"],

                        "section":
                            src["section"],

                        "score":
                            src["score"]
                    }

                    for src in sources

                ],

                "latency_ms": {

                    "retrieval":
                        retrieval_ms,

                    "generation":
                        round(
                            generation_ms,
                            2
                        ),

                    "total":
                        round(
                            total_ms,
                            2
                        )
                }
            }

        return response