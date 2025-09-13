from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from .user import User
from .tag import Tag


class DocumentBase(BaseModel):
    title: str
    content: Optional[str] = None
    content_type: str = "markdown"
    space_id: int
    parent_id: Optional[int] = None


class DocumentCreate(DocumentBase):
    tags: Optional[List[int]] = []


class DocumentUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    content_type: Optional[str] = None
    space_id: Optional[int] = None
    parent_id: Optional[int] = None
    status: Optional[str] = None
    tags: Optional[List[int]] = None


class DocumentList(BaseModel):
    id: int
    title: str
    file_name: Optional[str] = None
    file_type: Optional[str] = None
    status: str
    view_count: int
    created_at: datetime
    updated_at: datetime
    creator: User
    
    class Config:
        from_attributes = True


class Document(DocumentBase):
    id: int
    file_path: Optional[str] = None
    file_name: Optional[str] = None
    file_type: Optional[str] = None
    file_size: Optional[int] = None
    status: str
    version: int
    view_count: int
    created_at: datetime
    updated_at: datetime
    creator: User
    tags: List[Tag] = []
    
    class Config:
        from_attributes = True