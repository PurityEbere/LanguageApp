from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.domains.users.models import User
from app.domains.auth.schemas import ForgotPasswordRequest, ResetPasswordRequest
from app.core.security import create_reset_token, verify_reset_token, get_password_hash
from app.utils.emails import send_reset_password_email

router = APIRouter()

@router.post("/forgot-password")
async def forgot_password(request: ForgotPasswordRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    token = create_reset_token(user.email)
    background_tasks.add_task(send_reset_password_email, user.email, token)
    return {"msg": "Password reset link sent to your email"}


@router.post("/reset-password")
async def reset_password(request: ResetPasswordRequest, db: Session = Depends(get_db)):
    email = verify_reset_token(request.token)
    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.hashed_password = get_password_hash(request.new_password)
    db.add(user)
    db.commit()
    return {"msg": "Password reset successful"}
