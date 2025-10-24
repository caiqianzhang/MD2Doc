from fastapi import APIRouter
from app.api import auth

# 创建主路由实例
api_router = APIRouter()

# 包含认证路由
api_router.include_router(auth.router)

# 后续可以在这里添加其他路由模块