from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime, Date, Text, func
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base


class UserProgress(Base):
    __tablename__ = "user_progress"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

    total_xp = Column(Integer, default=0)
    level = Column(Integer, default=1)
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)

    total_lessons_completed = Column(Integer, default=0)
    total_courses_enrolled = Column(Integer, default=0)
    total_time_spent_minutes = Column(Integer, default=0)

    last_activity_date = Column(Date, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    user = relationship("User", back_populates="progress")
    daily_goals = relationship("DailyGoal", back_populates="user_progress", cascade="all, delete-orphan")
    achievements = relationship("UserAchievement", back_populates="user_progress", cascade="all, delete-orphan")


class DailyGoal(Base):
    __tablename__ = "daily_goals"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    progress_id = Column(Integer, ForeignKey("user_progress.id", ondelete="CASCADE"), nullable=False)

    goal_date = Column(Date, nullable=False, index=True)
    xp_goal = Column(Integer, default=50)
    xp_earned = Column(Integer, default=0)
    lessons_goal = Column(Integer, default=5)
    lessons_completed = Column(Integer, default=0)

    is_completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="daily_goals")
    user_progress = relationship("UserProgress", back_populates="daily_goals")


class Achievement(Base):
    __tablename__ = "achievements"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text)
    icon = Column(String(50))
    achievement_type = Column(String(50))  # streak, xp, lessons, etc.
    requirement_value = Column(Integer)
    xp_reward = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())

    user_achievements = relationship("UserAchievement", back_populates="achievement")


class UserAchievement(Base):
    __tablename__ = "user_achievements"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    progress_id = Column(Integer, ForeignKey("user_progress.id", ondelete="CASCADE"), nullable=False)
    achievement_id = Column(Integer, ForeignKey("achievements.id", ondelete="CASCADE"), nullable=False)

    unlocked_at = Column(DateTime, server_default=func.now())
    is_showcased = Column(Boolean, default=False)

    user = relationship("User", back_populates="achievements")
    user_progress = relationship("UserProgress", back_populates="achievements")
    achievement = relationship("Achievement", back_populates="user_achievements")


class UserStreak(Base):
    __tablename__ = "user_streaks"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)
    last_active_date = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)

    user = relationship("User", back_populates="streak")


class PracticeSession(Base):
    __tablename__ = "practice_sessions"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)

    started_at = Column(DateTime, server_default=func.now())
    ended_at = Column(DateTime, nullable=True)
    duration_seconds = Column(Integer, default=0)

    lessons_completed = Column(Integer, default=0)
    xp_earned = Column(Integer, default=0)
    average_accuracy = Column(Integer, default=0)

    user = relationship("User", back_populates="practice_sessions")
    course = relationship("Course", back_populates="practice_sessions")
    attempts = relationship("UserExerciseAttempt", back_populates="practice_session", cascade="all, delete-orphan")


class UserExerciseAttempt(Base):
    __tablename__ = "user_exercise_attempts"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False)
    session_id = Column(Integer, ForeignKey("practice_sessions.id", ondelete="CASCADE"), nullable=True)

    success = Column(Boolean, default=False)
    attempt_time = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="exercise_attempts")
    exercise = relationship("Exercise", back_populates="attempts")
    exercise_attempts = relationship("app.models.user_exercise_attempt.UserExerciseAttempt", back_populates="user")

class LeaderboardEntry(Base):
    __tablename__ = "leaderboard_entries"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    xp = Column(Integer, default=0)
    rank = Column(Integer, index=True)
    week_start = Column(Date, nullable=False)
    week_end = Column(Date, nullable=False)

    created_at = Column(DateTime, server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="leaderboard_entries")
