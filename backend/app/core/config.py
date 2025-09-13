from functools import lru_cache
from typing import List
try:
    from pydantic_settings import BaseSettings
except ImportError:
    from pydantic import BaseSettings
from pydantic import EmailStr


class Settings(BaseSettings):
    # 应用配置
    app_name: str = "Team Knowledge Base"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # 数据库配置
    database_url: str = "sqlite:///./knowledge_base.db"
    
    # JWT配置
    secret_key: str = "your-super-secret-key-here-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # 文件上传配置
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    upload_dir: str = "./uploads"
    allowed_file_types: str = "pdf,doc,docx,txt,md,ppt,pptx,xls,xlsx,png,jpg,jpeg,gif"
    
    # CORS配置
    allowed_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    
    # 日志配置
    log_level: str = "INFO"
    log_file: str = "./logs/app.log"
    
    # 管理员账户
    admin_username: str = "admin"
    admin_email: EmailStr = "admin@example.com"
    admin_password: str = "admin123"
    
    @property
    def allowed_file_types_list(self) -> List[str]:
        return [ext.strip().lower() for ext in self.allowed_file_types.split(',')]
    
    @property
    def allowed_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.allowed_origins.split(',')]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()