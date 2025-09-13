from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Query
from sqlalchemy.orm import Session
from ...db.database import get_db
from ...schemas.document import DocumentCreate, DocumentUpdate, Document as DocumentSchema, DocumentList
from ...schemas.user import User as UserSchema
from ...services.document import DocumentService
from ...core.deps import get_current_active_user

router = APIRouter()


@router.post("/", response_model=DocumentSchema)
async def create_document(
    document_create: DocumentCreate,
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_active_user)
):
    """创建文档"""
    return DocumentService.create_document(db, document_create, current_user.id)


@router.get("/{document_id}", response_model=DocumentSchema)
async def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_active_user)
):
    """获取文档详情"""
    return DocumentService.get_document(db, document_id, current_user.id)


@router.put("/{document_id}", response_model=DocumentSchema)
async def update_document(
    document_id: int,
    document_update: DocumentUpdate,
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_active_user)
):
    """更新文档"""
    return DocumentService.update_document(db, document_id, document_update, current_user.id)


@router.delete("/{document_id}")
async def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_active_user)
):
    """删除文档"""
    DocumentService.delete_document(db, document_id, current_user.id)
    return {"message": "文档删除成功"}


@router.get("/", response_model=dict)
async def get_documents(
    space_id: Optional[int] = Query(None, description="空间ID"),
    tag_ids: Optional[str] = Query(None, description="标签ID列表，逗号分隔"),
    status: Optional[str] = Query(None, description="文档状态"),
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_active_user)
):
    """获取文档列表"""
    tag_ids_list = None
    if tag_ids:
        tag_ids_list = [int(tag_id.strip()) for tag_id in tag_ids.split(',')]
    
    return DocumentService.get_documents(
        db, current_user.id, space_id, tag_ids_list, status, page, page_size
    )


@router.post("/{document_id}/upload", response_model=DocumentSchema)
async def upload_file(
    document_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_active_user)
):
    """上传文档文件"""
    return await DocumentService.upload_file(db, document_id, file, current_user.id)