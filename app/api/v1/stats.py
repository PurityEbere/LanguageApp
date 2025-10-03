from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.api.deps import get_current_user
from app.domains.users.models import User
from app.domains.users.schemas import UserResponse
from app.domains.users import crud

router = APIRouter()

@router.get("/leaderboard", response_model=List[UserResponse])
def get_leaderboard(
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get global leaderboard (top users by XP)"""
    return crud.get_leaderboard(db, limit)

@router.get("/global")
def get_global_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get global platform statistics"""
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active == True).count()
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_lessons_completed": 0,  # Query from progress table
        "total_xp_earned": db.query(User).with_entities(
            db.func.sum(User.total_xp)
        ).scalar() or 0
    }