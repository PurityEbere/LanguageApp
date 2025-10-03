from sqlalchemy.orm import declarative_base

Base = declarative_base()

from app.domains.users.models import User, VerificationToken, Exercise, UserExerciseAttempt
from app.domains.courses.models import Course, Lesson, Bubble, Step, UserStepAttempt
from app.domains.progress.models import UserProgress, UserStreak

__all__ = [
    "Base",
    "User",
    "VerificationToken",
    "Exercise",
    "UserExerciseAttempt",
    "Course",
    "Lesson",
    "Bubble",
    "Step",
    "UserStepAttempt",
    "UserProgress",
    "UserStreak",
]
