from pydantic import BaseModel
from typing import List, Optional
from app.core.constants import Language, LanguageLevel, ExerciseType


class ExerciseBase(BaseModel):
    exercise_type: ExerciseType
    question: str
    correct_answer: str
    options: Optional[List[str]] = None
    hints: Optional[List[str]] = None
    audio_url: Optional[str] = None


class ExerciseCreate(ExerciseBase):
    lesson_id: int
    order: int


class ExerciseResponse(ExerciseBase):
    id: int
    lesson_id: int
    order: int

    model_config = {"from_attributes": True}


class ExerciseAttempt(BaseModel):
    exercise_id: int
    user_answer: str


class ExerciseResult(BaseModel):
    exercise_id: int
    is_correct: bool
    correct_answer: str
    xp_earned: int


class LessonBase(BaseModel):
    title: str
    description: Optional[str] = None
    order: int
    xp_reward: int = 10


class LessonCreate(LessonBase):
    course_id: int


class LessonResponse(LessonBase):
    id: int
    course_id: int
    is_locked: bool

    model_config = {"from_attributes": True}


class LessonDetail(LessonResponse):
    exercises: List[ExerciseResponse] = []

    model_config = {"from_attributes": True}


class CourseBase(BaseModel):
    language: Language
    level: LanguageLevel
    title: str
    description: Optional[str] = None
    icon: Optional[str] = None


class CourseCreate(CourseBase):
    pass


class CourseResponse(CourseBase):
    id: int
    is_active: bool

    model_config = {"from_attributes": True}


class CourseDetail(CourseResponse):
    lessons: List[LessonResponse] = []

    model_config = {"from_attributes": True}


class LessonComplete(BaseModel):
    lesson_id: int
    score: int
    time_spent: int  # in seconds
    exercises_completed: int
