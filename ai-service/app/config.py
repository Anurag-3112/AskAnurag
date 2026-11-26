
import os

from dotenv import load_dotenv


load_dotenv()


class Settings:

    GEMINI_API_KEY = os.getenv(
        "GEMINI_API_KEY"
    )

    GEMINI_MODEL = os.getenv(
        "GEMINI_MODEL",
        "gemini-3-flash-preview"
    )

    GEMINI_FALLBACK_MODELS = [
        model.strip()
        for model in os.getenv(
            "GEMINI_FALLBACK_MODELS",
            "gemini-3.5-flash-lite,gemini-3.1-flash-lite,gemini-3.6-flash,gemini-flash-lite-latest"
        ).split(",")
        if model.strip()
    ]

    GEMINI_TIMEOUT_MS = int(
        os.getenv(
            "GEMINI_TIMEOUT_MS",
            "20000"
        )
    )

    CORS_ORIGINS = [
        origin.strip().rstrip("/")
        for origin in os.getenv(
            "CORS_ORIGINS",
            "https://askanurag.vercel.app"
            "http://localhost:5174,http://127.0.0.1:5174"
        ).split(",")
        if origin.strip()
    ]

    QDRANT_URL = os.getenv(
        "QDRANT_URL",
        "http://localhost:6333"
    )

    QDRANT_API_KEY = os.getenv(
        "QDRANT_API_KEY"
    )

    QDRANT_COLLECTION = os.getenv(
        "QDRANT_COLLECTION",
        "anurag_knowledge"
    )

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "BAAI/bge-small-en-v1.5"
    )

    RETRIEVAL_LIMIT = int(
        os.getenv(
            "RETRIEVAL_LIMIT",
            "5"
        )
    )

    SIMILARITY_THRESHOLD = float(
        os.getenv(
            "SIMILARITY_THRESHOLD",
            "0.45"
        )
    )


settings = Settings()
