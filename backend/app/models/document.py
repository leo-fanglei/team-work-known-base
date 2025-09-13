from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..db.database import Base


class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    content = Column(Text)
    content_type = Column(String(50), default="markdown")
    file_path = Column(String(500))
    file_name = Column(String(255))
    file_type = Column(String(50))
    file_size = Column(Integer)
    space_id = Column(Integer, ForeignKey("spaces.id"))
    creator_id = Column(Integer, ForeignKey("users.id"))
    updated_by = Column(Integer, ForeignKey("users.id"))
    parent_id = Column(Integer, ForeignKey("documents.id"))
    status = Column(String(20), default="draft")
    version = Column(Integer, default=1)
    view_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 关系
    space = relationship("Space", back_populates="documents")
    creator = relationship("User", back_populates="created_documents", foreign_keys=[creator_id])
    updater = relationship("User", back_populates="updated_documents", foreign_keys=[updated_by])
    parent = relationship("Document", remote_side=[id])
    children = relationship("Document", overlaps="parent")
    versions = relationship("DocumentVersion", back_populates="document")
    tags = relationship("DocumentTag", back_populates="document")
    comments = relationship("Comment", back_populates="document")
    favorites = relationship("DocumentFavorite", back_populates="document")
    tasks = relationship("Task", back_populates="document")


class DocumentVersion(Base):
    __tablename__ = "document_versions"
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    version_number = Column(Integer, nullable=False)
    title = Column(String(255), nullable=False)
    content = Column(Text)
    file_path = Column(String(500))
    change_summary = Column(Text)
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 关系
    document = relationship("Document", back_populates="versions")
    creator = relationship("User")
    
    __table_args__ = (UniqueConstraint('document_id', 'version_number', name='_document_version_uc'),)


class DocumentTag(Base):
    __tablename__ = "document_tags"
    
    id = Column(Integer, primary_key=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    tag_id = Column(Integer, ForeignKey("tags.id"), nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 关系
    document = relationship("Document", back_populates="tags")
    tag = relationship("Tag", back_populates="documents")
    creator = relationship("User")
    
    __table_args__ = (UniqueConstraint('document_id', 'tag_id', name='_document_tag_uc'),)


class DocumentFavorite(Base):
    __tablename__ = "document_favorites"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 关系
    user = relationship("User", back_populates="favorites")
    document = relationship("Document", back_populates="favorites")
    
    __table_args__ = (UniqueConstraint('user_id', 'document_id', name='_user_document_favorite_uc'),)