
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import get_rag_pipeline, router
from app.config import settings


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Preload FastEmbed / clients on server boot.
    # This prevents a cold start on the first chat request.
    get_rag_pipeline()
    yield


app = FastAPI(
    title="AskAnurag API",
    description=(
        "RAG-powered AI assistant representing "
        "Anurag Kumar's professional knowledge."
    ),
    version="0.1.0",
    lifespan=lifespan,
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
)


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AskAnurag",
    }


@app.api_route("/", methods=["GET", "HEAD"])
def root():
    return {
        "status": "healthy",
        "service": "AskAnurag",
    }


app.include_router(
    router,
    prefix="/api/v1",
)
