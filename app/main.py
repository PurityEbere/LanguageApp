from fastapi import FastAPI
from app.api.v1.auth import register, email_verification, login
from app.db.session import engine
from app.domains.users.models import Base

app = FastAPI(title="The Roots Backend API", version="1.0.0")

# Create database tables
Base.metadata.create_all(bind=engine)

app.include_router(register.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(email_verification.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(login.router, prefix="/api/v1/auth", tags=["auth"])
