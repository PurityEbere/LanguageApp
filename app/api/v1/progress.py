from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import get_current_user
from app.domains.users.models import User
from app.domains.progress.schemas import UserStatsResponse, StreakResponse
from app.domains.progress.service import ProgressService
from app.domains.progress import crud

router = APIRouter()

@router.get("/stats", response_model=UserStatsResponse)
def get_my_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get current user's learning statistics"""
    return ProgressService.get_user_stats(db, current_user.id)

@router.get("/streak", response_model=StreakResponse)
def get_my_streak(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get current user's streak information"""
    streak = crud.get_user_streak(db, current_user.id)
    
    if not streak:
        # Create initial streak
        streak = crud.create_or_update_streak(db, current_user.id)
    
    return streak

@router.get("/xp")
def get_xp_progress(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get XP progress towards daily goal"""
    # This is simplified - in production, track daily XP separately
    return {
        "total_xp": current_user.total_xp,
        "daily_goal": current_user.daily_goal,
        "today_xp": 0,  # Should query today's progress
        "goal_reached": False
    }