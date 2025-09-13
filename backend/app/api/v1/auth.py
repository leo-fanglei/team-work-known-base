from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...db.database import get_db
from ...schemas.user import UserCreate, UserLogin, Token, User as UserSchema
from ...services.auth import AuthService
from ...core.deps import get_current_active_user

router = APIRouter()


@router.post("/register", response_model=UserSchema)
async def register(
    user_create: UserCreate,
    db: Session = Depends(get_db)
):
    """用户注册"""
    return AuthService.create_user(db, user_create)


@router.post("/login", response_model=Token)
async def login(
    user_login: UserLogin,
    db: Session = Depends(get_db)
):
    """用户登录"""
    result = AuthService.login_user(db, user_login)
    return Token(**result)


@router.get("/me", response_model=UserSchema)
async def get_current_user_info(
    current_user: UserSchema = Depends(get_current_active_user)
):
    """获取当前用户信息"""
    return current_user


@router.post("/logout")
async def logout():
    """用户登出（客户端清除token）"""
    return {"message": "成功退出登录"}