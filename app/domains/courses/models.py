from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, JSON, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base


class Course(Base):
    __tablename__ = "courses"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    language_code = Column(String, nullable=False)  # e.g., "yo", "ha", "ig"
    language_name = Column(String, nullable=False)  # e.g., "Yoruba"
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    

    units = relationship("Unit", back_populates="course", cascade="all, delete-orphan")
    enrollments = relationship("CourseEnrollment", back_populates="course", cascade="all, delete-orphan")
    practice_sessions = relationship("PracticeSession", back_populates="course")


class Unit(Base):
    __tablename__ = "units"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    title = Column(String, nullable=False)
    order_index = Column(Integer, nullable=False)
    xp_required = Column(Integer, default=0)
    is_locked = Column(Boolean, default=True)

    course = relationship("Course", back_populates="units")
    lessons = relationship("Lesson", back_populates="unit", cascade="all, delete-orphan")


class Lesson(Base):
    __tablename__ = "lessons"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    unit_id = Column(Integer, ForeignKey("units.id", ondelete="CASCADE"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    order_index = Column(Integer, nullable=False)
    xp_reward = Column(Integer, default=10)
    is_active = Column(Boolean, default=True)

    unit = relationship("Unit", back_populates="lessons")
    bubbles = relationship("Bubble", back_populates="lesson", cascade="all, delete-orphan")
    completions = relationship("LessonCompletion", back_populates="lesson", cascade="all, delete-orphan")


class Bubble(Base):
    __tablename__ = "bubbles"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False)
    title = Column(String, nullable=False)
    order_index = Column(Integer, nullable=False)

    lesson = relationship("Lesson", back_populates="bubbles")
    steps = relationship("Step", back_populates="bubble", cascade="all, delete-orphan")


class Step(Base):
    __tablename__ = "steps"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    bubble_id = Column(Integer, ForeignKey("bubbles.id", ondelete="CASCADE"), nullable=False)
    step_type = Column(String, nullable=False)  # listen, match, chat, drag-drop
    order_index = Column(Integer, nullable=False)

    # Content
    title = Column(String, nullable=True)
    question = Column(Text, nullable=False)
    audio_text = Column(String, nullable=True)
    audio_url = Column(String, nullable=True)

    # Flexible data
    options = Column(JSON, nullable=True)  # for listen/chat
    pairs = Column(JSON, nullable=True)   # for match
    data = Column(JSON, nullable=True)    # for drag-drop
    answer = Column(JSON, nullable=False) # correct answer(s)

    bubble = relationship("Bubble", back_populates="steps")
    attempts = relationship("UserStepAttempt", back_populates="step", cascade="all, delete-orphan")


class UserStepAttempt(Base):
    __tablename__ = "user_step_attempts"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    step_id = Column(Integer, ForeignKey("steps.id", ondelete="CASCADE"), nullable=False)

    user_answer = Column(JSON, nullable=False)
    is_correct = Column(Boolean, nullable=False)
    time_taken = Column(Integer, default=0)
    attempted_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User")  # back_populates can be added if needed
    step = relationship("Step", back_populates="attempts")


class CourseEnrollment(Base):
    __tablename__ = "course_enrollments"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    current_unit_id = Column(Integer, ForeignKey("units.id", ondelete="SET NULL"))
    enrolled_at = Column(DateTime, default=datetime.utcnow)
    total_xp = Column(Integer, default=0)
    streak_days = Column(Integer, default=0)
    last_practice_date = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)

    user = relationship("User", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")


class LessonCompletion(Base):
    __tablename__ = "lesson_completions"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    lesson_id = Column(Integer, ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False)
    xp_earned = Column(Integer, default=0)
    accuracy_percentage = Column(Integer, default=0)
    time_spent_seconds = Column(Integer, default=0)
    completed_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="lesson_completions")
    lesson = relationship("Lesson", back_populates="completions")
