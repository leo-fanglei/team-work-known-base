from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from .user import User


class SpaceBase(BaseModel):
    name: str
    description: Optional[str] = None
    key: str
    is_private: bool = False


class SpaceCreate(SpaceBase):
    pass


class SpaceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    key: Optional[str] = None
    is_private: Optional[bool] = None


class Space(SpaceBase):
    id: int
    created_at: datetime
    updated_at: datetime
    creator: User
    
    class Config:
        from_attributes = True