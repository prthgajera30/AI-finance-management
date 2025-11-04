"""
Application configuration
Loads settings from environment variables
"""

from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "FinAgent API"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Database - with default for testing
    DATABASE_URL: str = "sqlite:///./test.db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Security - with default for testing
    SECRET_KEY: str = "test-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:3001"]
    
    # API Keys
    MARKET_DATA_API_KEY: str = ""
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        # Allow environment variables to override defaults
        env_file_encoding = 'utf-8'

# Create settings instance
settings = Settings()
