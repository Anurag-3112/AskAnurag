from typing import Optional

from fastapi import APIRouter, HTTPException

from app.schemas.chat import (
    ChatRequest,
    ChatResponse
)

from app.rag.pipeline import RAGPipeline


router = APIRouter()

_rag: Optional[RAGPipeline] = None


def get_rag_pipeline() -> RAGPipeline:
    global _rag
    if _rag is None:
        _rag = RAGPipeline()
    return _rag


@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):
    message = request.message.strip()
    if not message:
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty."
        )

    try:
        rag = get_rag_pipeline()
        result = rag.ask(
            message,
            developer_mode=request.developer_mode
        )

        return ChatResponse(
            answer=result["answer"],
            sources=result["sources"],
            debug=result.get("debug")
        )

    except Exception as exc:

        print(f"Chat error: {exc}")

        status_code = getattr(exc, "code", None)
        msg = str(exc).upper()
        if status_code == 429 or "RESOURCE_EXHAUSTED" in msg:
            raise HTTPException(
                status_code=429,
                detail="AI model rate limit or daily quota exceeded. Please try again later or update your Gemini API key/model."
            )
        if status_code in (503, 504) or any(
            token in msg for token in ("503", "UNAVAILABLE", "504", "DEADLINE_EXCEEDED", "TIMEOUT", "TIMED OUT")
        ):
            raise HTTPException(
                status_code=503,
                detail="AI service is temporarily experiencing high demand. Please try again in a moment."
            )

        raise HTTPException(
            status_code=500,
            detail="Failed to generate response."
        )


@router.get("/about")
def about():

    return {
        "name": "Anurag Kumar",
        "role": (
            "Software Engineer / "
            "Generative AI Developer"
        ),
        "suggested_questions": [
            "Tell me about ReadyBuy",
            "What technologies have you worked with?",
            "What experience do you have with scalable backends?",
            "Tell me about your GenAI experience",
            "Which project are you most proud of?"
        ]
    }