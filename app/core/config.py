from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # PostgreSQL (Production/Development)
    DATABASE_URL: str 
    # DATABASE_URL: str = "DATABASE_URL"

    # SQLite (Backup/Simple Development) - Uncomment to use
    # DATABASE_URL: str = "sqlite:///./app.db"
    JWT_SECRET_KEY: str = "supersecretkey"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 60
    MAILTRAP_USER: str = "your_mailtrap_user"
    MAILTRAP_PASS: str = "your_mailtrap_pass"
    MAILTRAP_HOST: str = "smtp.mailtrap.io"
    MAILTRAP_PORT: int = 587
    
    class Config:
        env_file = ".env"  # 👈 tells Pydantic to load environment variables
        env_file_encoding = "utf-8"

settings = Settings()
