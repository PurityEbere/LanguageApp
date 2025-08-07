from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # PostgreSQL (Production/Development)
    DATABASE_URL: str = "postgresql+asyncpg://myuser:mypassword@db:5432/mydatabase"

    # SQLite (Backup/Simple Development) - Uncomment to use
    # DATABASE_URL: str = "sqlite:///./app.db"
    JWT_SECRET_KEY: str = "supersecretkey"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 60
    MAILTRAP_USER: str = "your_mailtrap_user"
    MAILTRAP_PASS: str = "your_mailtrap_pass"
    MAILTRAP_HOST: str = "smtp.mailtrap.io"
    MAILTRAP_PORT: int = 587

settings = Settings()
