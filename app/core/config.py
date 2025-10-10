from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # Project
    PROJECT_NAME: str = "Language Learning Platform"
    API_V1_STR: str = "/api/v1"
    BASE_URL: str = Field(..., env="BASE_URL")

    # Security / JWT
    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(7, env="REFRESH_TOKEN_EXPIRE_DAYS")

    JWT_SECRET_KEY: str = Field(..., env="JWT_SECRET_KEY")
    JWT_ALGORITHM: str = Field("HS256", env="JWT_ALGORITHM")
    JWT_EXPIRATION_MINUTES: int = Field(60, env="JWT_EXPIRATION_MINUTES")

    # Database
    DATABASE_URL: str = Field(..., env="DATABASE_URL")

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    # Email (generic SMTP, e.g., Gmail)
    SMTP_HOST: str = Field("smtp.gmail.com", env="SMTP_HOST")
    SMTP_PORT: int = Field(587, env="SMTP_PORT")
    SMTP_USER: str = Field("", env="SMTP_USER")
    SMTP_PASSWORD: str = Field("", env="SMTP_PASSWORD")
    EMAIL_FROM: str = Field(..., env="EMAIL_FROM")
    SMTP_API_KEY: str = Field(..., env="SMTP_API_KEY")
    SMTP_URL: str = Field(..., env="SMTP_URL")


    # Mailtrap (for staging/dev testing)
    MAILTRAP_USER: str = Field(..., env="MAILTRAP_USER")
    MAILTRAP_PASS: str = Field(..., env="MAILTRAP_PASS")
    MAILTRAP_HOST: str = Field("smtp.mailtrap.io", env="MAILTRAP_HOST")
    MAILTRAP_PORT: int = Field(587, env="MAILTRAP_PORT")

    # Redis (for caching/sessions)
    REDIS_URL: str = Field("redis://localhost:6379/0", env="REDIS_URL")

    # App Settings
    VERIFICATION_TOKEN_EXPIRE_HOURS: int = Field(24, env="VERIFICATION_TOKEN_EXPIRE_HOURS")
    PASSWORD_RESET_TOKEN_EXPIRE_HOURS: int = Field(1, env="PASSWORD_RESET_TOKEN_EXPIRE_HOURS")

    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"  # ignore extra variables in .env
    }


settings = Settings()
