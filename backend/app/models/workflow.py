from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from ..db.database import Base


class WorkflowState(Base):
    __tablename__ = "workflow_states"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500))
    color = Column(String(7), default="#1890ff")
    order_index = Column(Integer, default=0)
    is_initial = Column(Boolean, default=False)
    is_final = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class WorkflowTransition(Base):
    __tablename__ = "workflow_transitions"
    
    id = Column(Integer, primary_key=True, index=True)
    from_state_id = Column(Integer)
    to_state_id = Column(Integer)
    name = Column(String(100), nullable=False)
    required_permission = Column(String(20), default="write")
    created_at = Column(DateTime(timezone=True), server_default=func.now())