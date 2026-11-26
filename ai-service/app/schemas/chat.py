from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    developer_mode: bool = False


class Source(BaseModel):
    source: Optional[str] = None
    document_type: Optional[str] = None
    project: Optional[str] = None
    document_title: Optional[str] = None
    section: Optional[str] = None
    parent_section: Optional[str] = None
    owner: Optional[str] = None
    page: Optional[int] = None
    chunk_index: Optional[int] = None
    score: float
    excerpt: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]
    debug: Optional[Dict[str, Any]] = None