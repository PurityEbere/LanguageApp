from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
import time
import datetime

from app.core.config import settings
from app.db.session import engine
from app.db.base import Base  # imports all models and registers tables

# Routers
from app.api.v1 import users, languages, courses, progress, stats
from app.api.v1.auth import login, register, logout, verify_email, reset_password, token_refresh

# Initialize logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

START_TIME = datetime.datetime.utcnow()


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="RootApp API",

    openapi_url=f"{settings.API_V1_STR}/openapi.json",

    docs_url="/docs",
    redoc_url="/redoc",
)


# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware for request timing
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# Global Exception Handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "detail": exc.detail},
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unexpected error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"status": "error", "detail": "Internal Server Error"},
    )

# Include routers
auth_prefix = f"{settings.API_V1_STR}/auth"
app.include_router(login.router, prefix=auth_prefix, tags=["auth"])
app.include_router(register.router, prefix=auth_prefix, tags=["auth"])
app.include_router(logout.router, prefix=auth_prefix, tags=["auth"])
app.include_router(verify_email.router, prefix=auth_prefix, tags=["auth"])
app.include_router(reset_password.router, prefix=auth_prefix, tags=["auth"])
app.include_router(token_refresh.router, prefix=auth_prefix, tags=["auth"])

app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(languages.router, prefix=f"{settings.API_V1_STR}/languages", tags=["languages"])
app.include_router(courses.router, prefix=f"{settings.API_V1_STR}/courses", tags=["courses"])
app.include_router(progress.router, prefix=f"{settings.API_V1_STR}/progress", tags=["progress"])
app.include_router(stats.router, prefix=f"{settings.API_V1_STR}/stats", tags=["stats"])

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to RootApp API", "version": "1.0.0"}

# Health check endpoint
@app.get("/health")
def health_check():
    uptime = datetime.datetime.utcnow() - START_TIME
    return {
        "status": "healthy",
        "uptime_seconds": uptime.total_seconds(),
        "version": "1.0.0"
    }

# Create database tables (all models must be imported in Base)
Base.metadata.create_all(bind=engine, checkfirst=True)

# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    logger.info("Application starting up...")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Application shutting down...")

# Run the server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
