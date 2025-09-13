from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from .user import User


class CommentBase(BaseModel):
    content: str
    parent_id: Optional[int] = None


class CommentCreate(CommentBase):
    document_id: int


class CommentUpdate(BaseModel):
    content: Optional[str] = None
    is_resolved: Optional[bool] = None


class Comment(CommentBase):
    id: int
    document_id: int
    is_resolved: bool
    created_at: datetime
    updated_at: datetime
    user: User
    
    class Config:
        from_attributes = True