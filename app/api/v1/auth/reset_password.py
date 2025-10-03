from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.domains.users.models import User
from app.domains.auth.schemas import ForgotPasswordRequest, ResetPasswordRequest
from app.core.security import create_password_reset_token, decode_token, get_password_hash
from app.utils.email import send_reset_password_email

router = APIRouter()  # ✅ This is essential for FastAPI

@router.post("/forgot-password")
async def forgot_password(
    request: ForgotPasswordRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    token = create_password_reset_token(user.email)
    background_tasks.add_task(send_reset_password_email, user.email, token)
    return {"msg": "Password reset link sent to your email"}


@router.post("/reset-password")
async def reset_password(request: ResetPasswordRequest, db: Session = Depends(get_db)):
    try:
        payload = decode_token(request.token)
        if payload.get("type") != "password_reset":
            raise HTTPException(status_code=400, detail="Invalid token type")
        email = payload.get("email")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.hashed_password = get_password_hash(request.new_password)
    db.add(user)
    db.commit()
    return {"msg": "Password reset successful"}
