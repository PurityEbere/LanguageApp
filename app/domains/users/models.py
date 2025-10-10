from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum, ForeignKey, Date, Text, func
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base
from app.core.constants import UserRole


# ----------------- USER -----------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True, nullable=True, unique=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    language_spoken = Column(String, nullable=True)
    language_learning = Column(String, nullable=True)
    daily_goal = Column(Integer, default=20)
    learning_reason = Column(String, nullable=True)
    role = Column(Enum(UserRole), default=UserRole.USER)
    profile_picture = Column(String, nullable=True)
    bio = Column(String, nullable=True)
    native_language = Column(String, default="english")
    total_xp = Column(Integer, default=0)
    lingots = Column(Integer, default=0)
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)

    # Relationships
    verification_tokens = relationship("VerificationToken", back_populates="user", cascade="all, delete-orphan")
    enrollments = relationship("CourseEnrollment", back_populates="user", cascade="all, delete-orphan")
    lesson_completions = relationship("LessonCompletion", back_populates="user", cascade="all, delete-orphan")
    exercise_attempts = relationship("UserExerciseAttempt", back_populates="user", cascade="all, delete-orphan")
    progress = relationship("UserProgress", back_populates="user", uselist=False)
    streak = relationship("UserStreak", back_populates="user", uselist=False)
    daily_goals = relationship("DailyGoal", back_populates="user", cascade="all, delete-orphan")
    achievements = relationship("UserAchievement", back_populates="user", cascade="all, delete-orphan")
    practice_sessions = relationship("PracticeSession", back_populates="user", cascade="all, delete-orphan")
    leaderboard_entries = relationship("LeaderboardEntry", back_populates="user", cascade="all, delete-orphan")


# ----------------- VERIFICATION TOKEN -----------------
class VerificationToken(Base):
    __tablename__ = "verification_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token = Column(String, unique=True, index=True, nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=False)
    is_used = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)

    user = relationship("User", back_populates="verification_tokens")


# ----------------- EXERCISE -----------------
class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship
    attempts = relationship("UserExerciseAttempt", back_populates="exercise", cascade="all, delete-orphan")


# ----------------- USER EXERCISE ATTEMPT -----------------
class UserExerciseAttempt(Base):
    __tablename__ = "user_exercise_attempts"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False)
    session_id = Column(Integer, ForeignKey("practice_sessions.id", ondelete="CASCADE"), nullable=True)

    success = Column(Boolean, default=False)
    attempt_time = Column(DateTime, server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="exercise_attempts")
    exercise = relationship("Exercise", back_populates="attempts")
    session = relationship("PracticeSession", back_populates="attempts")


# ----------------- USER PROGRESS -----------------
# class UserProgress(Base):
#     __tablename__ = "user_progress"
#     __table_args__ = {"extend_existing": True}

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

#     total_xp = Column(Integer, default=0)
#     level = Column(Integer, default=1)
#     current_streak = Column(Integer, default=0)
#     longest_streak = Column(Integer, default=0)

#     total_lessons_completed = Column(Integer, default=0)
#     total_courses_enrolled = Column(Integer, default=0)
#     total_time_spent_minutes = Column(Integer, default=0)

#     last_activity_date = Column(Date, nullable=True)
#     created_at = Column(DateTime, server_default=func.now())
#     updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

#     user = relationship("User", back_populates="progress")
#     daily_goals = relationship("DailyGoal", back_populates="user_progress", cascade="all, delete-orphan")
#     achievements = relationship("UserAchievement", back_populates="user_progress", cascade="all, delete-orphan")


# ----------------- DAILY GOAL -----------------
# class DailyGoal(Base):
#     __tablename__ = "daily_goals"
#     __table_args__ = {"extend_existing": True}

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
#     progress_id = Column(Integer, ForeignKey("user_progress.id", ondelete="CASCADE"), nullable=False)

#     goal_date = Column(Date, nullable=False, index=True)
#     xp_goal = Column(Integer, default=50)
#     xp_earned = Column(Integer, default=0)
#     lessons_goal = Column(Integer, default=5)
#     lessons_completed = Column(Integer, default=0)

#     is_completed = Column(Boolean, default=False)
#     completed_at = Column(DateTime, nullable=True)
#     created_at = Column(DateTime, server_default=func.now())

#     user = relationship("User", back_populates="daily_goals")
#     user_progress = relationship("UserProgress", back_populates="daily_goals")


# ----------------- USER STREAK -----------------
# class UserStreak(Base):
#     __tablename__ = "user_streaks"
#     __table_args__ = {"extend_existing": True}

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
#     current_streak = Column(Integer, default=0)
#     longest_streak = Column(Integer, default=0)
#     last_active_date = Column(DateTime, nullable=True)
#     is_active = Column(Boolean, default=True)

#     user = relationship("User", back_populates="streak")
