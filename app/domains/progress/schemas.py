from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date


class UserStatsResponse(BaseModel):
    user_id: int
    total_xp: int
    level: int
    current_streak: int
    longest_streak: int
    total_lessons_completed: int
    total_courses_enrolled: int
    total_time_spent_minutes: int
    last_activity_date: Optional[date]

    model_config = {"from_attributes": True}


class StreakResponse(BaseModel):
    user_id: int
    current_streak: int
    longest_streak: int
    last_active_date: Optional[datetime]
    is_active: bool

    model_config = {"from_attributes": True}
