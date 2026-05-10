import os
from typing import List
from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl, validator

class Settings(BaseSettings):
    PROJECT_NAME: str = "CognitiveMesh-Orchestrator"
    API_V1_STR: str = "/api/v1"
    
    # Security & Auth
    JWT_SECRET: str = "DEVELOPMENT_SECRET_CHANGE_THIS"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    
    # Database Connections
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/meshdb"
    REDIS_URL: str = "redis://cache:6379/0"
    
    # AI / RAG Config
    CHROMA_PERSIST_DIR: str = "./data/chromadb"
    VECTOR_EMBEDDING_MODEL: str = "text-embedding-3-small"
    DEFAULT_LLM_MODEL: str = "gpt-4-turbo-preview"
    
    # Dynamic parsing for CORS origins
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
