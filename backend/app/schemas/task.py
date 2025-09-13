from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from .user import User


class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "todo"
    priority: str = "medium"
    due_date: Optional[datetime] = None


class TaskCreate(TaskBase):
    assignee_id: Optional[int] = None
    document_id: Optional[int] = None
    space_id: Optional[int] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    assignee_id: Optional[int] = None
    reviewer_id: Optional[int] = None
    due_date: Optional[datetime] = None


class Task(TaskBase):
    id: int
    assignee_id: Optional[int] = None
    creator_id: int
    reviewer_id: Optional[int] = None
    document_id: Optional[int] = None
    space_id: Optional[int] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    creator: User
    assignee: Optional[User] = None
    
    class Config:
        from_attributes = True