from typing import Optional, List, Any
from pydantic import BaseModel
from .document import DocumentList


class SearchQuery(BaseModel):
    query: str
    tags: Optional[List[str]] = []
    space_id: Optional[int] = None
    content_type: Optional[str] = None
    status: Optional[str] = None
    created_after: Optional[str] = None
    created_before: Optional[str] = None
    page: int = 1
    page_size: int = 20


class SearchResult(BaseModel):
    documents: List[DocumentList]
    total: int
    page: int
    page_size: int
    total_pages: int
    query: str
    filters: dict