import os
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from fastapi import HTTPException, status, UploadFile
from ..models.document import Document, DocumentTag, DocumentVersion
from ..models.tag import Tag
from ..models.user import User
from ..schemas.document import DocumentCreate, DocumentUpdate
from ..core.config import get_settings

settings = get_settings()


class DocumentService:
    @staticmethod
    def create_document(db: Session, document_create: DocumentCreate, user_id: int) -> Document:
        # 创建文档
        db_document = Document(
            title=document_create.title,
            content=document_create.content,
            content_type=document_create.content_type,
            space_id=document_create.space_id,
            creator_id=user_id,
            updated_by=user_id,
            parent_id=document_create.parent_id
        )
        
        db.add(db_document)
        db.flush()  # 获取ID但不提交
        
        # 添加标签
        if document_create.tags:
            for tag_id in document_create.tags:
                doc_tag = DocumentTag(
                    document_id=db_document.id,
                    tag_id=tag_id,
                    created_by=user_id
                )
                db.add(doc_tag)
        
        # 创建版本记录
        version = DocumentVersion(
            document_id=db_document.id,
            version_number=1,
            title=document_create.title,
            content=document_create.content,
            created_by=user_id
        )
        db.add(version)
        
        db.commit()
        db.refresh(db_document)
        
        return db_document
    
    @staticmethod
    def get_document(db: Session, document_id: int, user_id: int) -> Document:
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="文档不存在"
            )
        
        # 增加浏览次数
        document.view_count += 1
        db.commit()
        
        return document
    
    @staticmethod
    def update_document(
        db: Session, document_id: int, document_update: DocumentUpdate, user_id: int
    ) -> Document:
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="文档不存在"
            )
        
        # 更新文档字段
        update_data = document_update.dict(exclude_unset=True, exclude={"tags"})
        for field, value in update_data.items():
            setattr(document, field, value)
        
        document.updated_by = user_id
        document.version += 1
        
        # 创建新版本记录
        version = DocumentVersion(
            document_id=document.id,
            version_number=document.version,
            title=document.title,
            content=document.content,
            change_summary="Updated via API",
            created_by=user_id
        )
        db.add(version)
        
        # 更新标签
        if document_update.tags is not None:
            # 删除现有标签
            db.query(DocumentTag).filter(DocumentTag.document_id == document_id).delete()
            
            # 添加新标签
            for tag_id in document_update.tags:
                doc_tag = DocumentTag(
                    document_id=document_id,
                    tag_id=tag_id,
                    created_by=user_id
                )
                db.add(doc_tag)
        
        db.commit()
        db.refresh(document)
        
        return document
    
    @staticmethod
    def delete_document(db: Session, document_id: int, user_id: int) -> bool:
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="文档不存在"
            )
        
        # 删除文档文件（如果存在）
        if document.file_path and os.path.exists(document.file_path):
            try:
                os.remove(document.file_path)
            except Exception as e:
                print(f"删除文件失败: {e}")
        
        db.delete(document)
        db.commit()
        
        return True
    
    @staticmethod
    def get_documents(
        db: Session,
        user_id: int,
        space_id: Optional[int] = None,
        tag_ids: Optional[List[int]] = None,
        status: Optional[str] = None,
        page: int = 1,
        page_size: int = 20
    ) -> dict:
        from sqlalchemy.orm import joinedload
        
        query = db.query(Document).options(
            joinedload(Document.creator),
            joinedload(Document.tags).joinedload(DocumentTag.tag)
        )
        
        # 过滤条件
        if space_id:
            query = query.filter(Document.space_id == space_id)
        
        if status:
            query = query.filter(Document.status == status)
        
        if tag_ids:
            query = query.join(DocumentTag).filter(DocumentTag.tag_id.in_(tag_ids))
        
        # 分页
        total = query.count()
        offset = (page - 1) * page_size
        documents = query.offset(offset).limit(page_size).all()
        
        # 转换为字典格式
        documents_data = []
        for doc in documents:
            doc_dict = {
                "id": doc.id,
                "title": doc.title,
                "file_name": doc.file_name,
                "file_type": doc.file_type,
                "status": doc.status,
                "view_count": doc.view_count,
                "created_at": doc.created_at.isoformat(),
                "updated_at": doc.updated_at.isoformat(),
                "creator": {
                    "id": doc.creator.id,
                    "username": doc.creator.username,
                    "email": doc.creator.email,
                    "first_name": doc.creator.first_name,
                    "last_name": doc.creator.last_name,
                    "role": doc.creator.role,
                    "avatar_url": doc.creator.avatar_url,
                    "is_active": doc.creator.is_active,
                    "created_at": doc.creator.created_at.isoformat(),
                    "updated_at": doc.creator.updated_at.isoformat()
                }
            }
            documents_data.append(doc_dict)
        
        return {
            "documents": documents_data,
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": (total + page_size - 1) // page_size
        }
    
    @staticmethod
    async def upload_file(
        db: Session, document_id: int, file: UploadFile, user_id: int
    ) -> Document:
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="文档不存在"
            )
        
        # 检查文件类型
        file_extension = file.filename.split('.')[-1].lower()
        if file_extension not in settings.allowed_file_types_list:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"不支持的文件类型: {file_extension}"
            )
        
        # 检查文件大小
        content = await file.read()
        if len(content) > settings.max_file_size:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="文件大小超出限制"
            )
        
        # 保存文件
        upload_dir = os.path.join(settings.upload_dir, str(document.space_id))
        os.makedirs(upload_dir, exist_ok=True)
        
        file_path = os.path.join(upload_dir, f"{document_id}_{file.filename}")
        with open(file_path, "wb") as f:
            f.write(content)
        
        # 更新文档记录
        document.file_path = file_path
        document.file_name = file.filename
        document.file_type = file_extension
        document.file_size = len(content)
        document.updated_by = user_id
        
        db.commit()
        db.refresh(document)
        
        return document