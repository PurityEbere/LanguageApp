from datetime import datetime
from pydantic import BaseModel
from typing import Any, List, Optional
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


class CourseBase(BaseModel):
    language_code: str
    language_name: str
    title: str
    description: Optional[str] = None
    
    model_config = {"from_attributes": True}

class CourseResponse(CourseBase):
    id: int
    is_active: bool

    model_config = {"from_attributes": True}


class LessonComplete(BaseModel):
    lesson_id: int
    score: int
    time_spent: int  # in seconds
    exercises_completed: int

class CourseEnroll(BaseModel):
    course_id: int

class EnrollmentResponse(BaseModel):
    id: int
    user_id: int
    course_id: int
    total_xp: int
    streak_days: int
    last_practice_date: Optional[datetime]
    is_active: bool
    enrolled_at: datetime

    model_config = {"from_attributes": True}

class CourseResponse(BaseModel):
    id: int
    language_code: str
    language_name: str
    title: str
    description: Optional[str]
    is_active: bool

    model_config = {"from_attributes": True}


class ResponseSchema(BaseModel):
    status: str
    message: str
    data: Optional[Any] = None

class StepSchema(BaseModel):
    id: int
    bubble_id: int
    step_type: str  
    order_index: int

    # Content
    title: Optional[str] = None
    question: str
    audio_text: Optional[str] = None
    audio_url: Optional[str] = None
    options: Optional[Any] = None  
    pairs: Optional[Any] = None    
    data: Optional[Any] = None     
    answer: Any                    
    

    model_config = {"from_attributes": True}

class BubbleSchema(BaseModel):
    id: int
    # lesson_id: int
    title: str
    order_index: int
    steps: Optional[List[StepSchema]] = None

    model_config = {"from_attributes": True}

class LessonResponse(BaseModel):
    id: int
    unit_id: int
    title: str

    model_config = {"from_attributes": True}

class LessonResponseFull(LessonResponse):
    
    bubbles: List[BubbleSchema] = None

    model_config = {"from_attributes": True}

class UnitResponse(BaseModel):
    id: int
    title: str
    order_index: int
    xp_required: int
    is_locked: bool

    lessons: List[LessonResponse] = None

    model_config = {"from_attributes": True}

class CourseDetail(CourseResponse):
    units: Optional[List[UnitResponse]] = []

    model_config = {"from_attributes": True}
