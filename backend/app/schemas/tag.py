from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TagBase(BaseModel):
    name: str
    description: Optional[str] = None
    color: str = "#1890ff"


class TagCreate(TagBase):
    pass


class TagUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    color: Optional[str] = None


class Tag(TagBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True