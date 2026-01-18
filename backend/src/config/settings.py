from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    NEON_DB_URL: str
    DATABASE_ECHO: bool = False

    # Auth settings
    BETTER_AUTH_SECRET: str
    BETTER_AUTH_URL: str

    # App settings
    ENVIRONMENT: str = "development"
    DEBUG: bool = False
    APP_NAME: str = "Todo Backend API"
    API_V1_PREFIX: str = "/api/v1"

    # JWT settings
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRES_DELTA: int = 86400  # 24 hours in seconds

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()