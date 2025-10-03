from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.domains.auth.schemas import TokenRefreshRequest, TokenRefreshResponse
from app.domains.auth.service import AuthService

router = APIRouter()

@router.post("/token/refresh", response_model=TokenRefreshResponse)
def refresh_token(
    refresh_data: TokenRefreshRequest,
    db: Session = Depends(get_db)
):
    """Get new access token using refresh token"""
    access_token = AuthService.refresh_access_token(db, refresh_data.refresh_token)
    
    return TokenRefreshResponse(
        access_token=access_token,
        token_type="bearer"
    )