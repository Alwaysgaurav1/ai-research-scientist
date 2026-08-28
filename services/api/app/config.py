from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str = 'sqlite+aiosqlite:///:memory:'
    REDIS_URL: str = 'redis://localhost:6379/0'
    QDRANT_URL: str = 'http://localhost:6333'
    OPENAI_API_KEY: str = ''
    OPENAI_MODEL: str = 'gpt-4o'
    LOG_LEVEL: str = 'INFO'
    CORS_ORIGINS: list[str] = ['http://localhost:3000']
    API_HOST: str = '0.0.0.0'
    API_PORT: int = 8000
    SECRET_KEY: str = 'changeme'
    EMBEDDING_MODEL: str = 'BAAI/bge-base-en-v1.5'
    EMBEDDING_DIMENSION: int = 768
    RERANKER_MODEL: str = 'cross-encoder/ms-marco-MiniLM-L-6-v2'
    API_RATE_LIMIT: int = 100
    API_RATE_LIMIT_WINDOW: int = 60
    
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')

@lru_cache()
def get_settings() -> Settings:
    return Settings()