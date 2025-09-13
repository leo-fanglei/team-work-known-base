import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from .db.database import engine, SessionLocal
from .core.config import get_settings
from .api.v1.auth import router as auth_router
from .api.v1.documents import router as documents_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="团队知识库管理工具API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["认证"]
)

app.include_router(
    documents_router,
    prefix="/api/v1/documents",
    tags=["文档管理"]
)


@app.on_event("startup")
async def startup_event():
    """应用启动时的初始化操作"""
    # 创建数据库表
    from .models import user, document, space, tag, permission, comment, task, system, workflow
    from .db.database import Base
    
    Base.metadata.create_all(bind=engine)
    
    # 创建上传目录
    os.makedirs(settings.upload_dir, exist_ok=True)
    os.makedirs("./logs", exist_ok=True)
    
    # 初始化数据库数据
    db = SessionLocal()
    try:
        # 检查是否已有管理员用户
        result = db.execute(text("SELECT COUNT(*) FROM users WHERE role = 'admin'"))
        admin_count = result.scalar()
        
        if admin_count == 0:
            # 创建默认管理员
            from .core.security import get_password_hash
            
            admin_password_hash = get_password_hash(settings.admin_password)
            db.execute(text("""
                INSERT INTO users (username, email, password_hash, role, first_name, last_name, is_active)
                VALUES (:username, :email, :password_hash, 'admin', 'Admin', 'User', 1)
            """), {
                "username": settings.admin_username,
                "email": settings.admin_email,
                "password_hash": admin_password_hash
            })
            
            # 创建默认空间
            db.execute(text("""
                INSERT INTO spaces (name, description, key, creator_id)
                VALUES 
                ('General', '默认通用空间', 'GEN', 1),
                ('Documentation', '文档管理空间', 'DOC', 1),
                ('Projects', '项目管理空间', 'PROJ', 1)
            """))
            
            # 创建默认标签
            db.execute(text("""
                INSERT INTO tags (name, description, color, created_by)
                VALUES 
                ('Important', '重要文档', '#ff4d4f', 1),
                ('Draft', '草稿文档', '#faad14', 1),
                ('Review', '待审核', '#1890ff', 1),
                ('Archived', '已归档', '#8c8c8c', 1),
                ('Tutorial', '教程文档', '#52c41a', 1)
            """))
            
            db.commit()
            print("默认数据初始化完成")
    
    except Exception as e:
        print(f"初始化数据库失败: {e}")
        db.rollback()
    finally:
        db.close()


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": f"欢迎使用 {settings.app_name}",
        "version": settings.app_version,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "ok", "message": "服务运行正常"}