from typing import Optional
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """应用配置管理类"""
    # 数据库配置
    DATABASE_URL: str = "sqlite:///./app.db"
    
    # JWT认证配置
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24小时
    
    # 文件上传配置
    MAX_FILE_SIZE: int = 102400  # 100KB
    UPLOAD_FOLDER: str = "./uploads"
    
    # 模板配置
    TEMPLATE_FOLDER: str = "./templates"
    
    # 应用配置
    PROJECT_NAME: str = "MD2Doc"
    VERSION: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """获取配置实例（单例模式）"""
    return Settings()