from sqlalchemy.orm import Session
from typing import List, Optional
from app.domains.courses.models import Course, Lesson, Exercise
from app.domains.courses.schemas import CourseCreate, LessonCreate, ExerciseCreate
from app.core.constants import Language, LanguageLevel

def get_course_by_id(db: Session, course_id: int) -> Optional[Course]:
    """Get course by ID"""
    return db.query(Course).filter(Course.id == course_id).first()

def get_courses_by_language(db: Session, language: Language) -> List[Course]:
    """Get all courses for a specific language"""
    return db.query(Course).filter(Course.language == language, Course.is_active == True).all()

def get_all_courses(db: Session) -> List[Course]:
    """Get all active courses"""
    return db.query(Course).filter(Course.is_active == True).all()

def create_course(db: Session, course: CourseCreate) -> Course:
    """Create new course"""
    db_course = Course(**course.dict())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def get_lesson_by_id(db: Session, lesson_id: int) -> Optional[Lesson]:
    """Get lesson by ID"""
    return db.query(Lesson).filter(Lesson.id == lesson_id).first()

def get_lessons_by_course(db: Session, course_id: int) -> List[Lesson]:
    """Get all lessons for a course"""
    return db.query(Lesson).filter(Lesson.course_id == course_id).order_by(Lesson.order).all()

def create_lesson(db: Session, lesson: LessonCreate) -> Lesson:
    """Create new lesson"""
    db_lesson = Lesson(**lesson.dict())
    db.add(db_lesson)
    db.commit()
    db.refresh(db_lesson)
    return db_lesson

def unlock_lesson(db: Session, lesson_id: int) -> Optional[Lesson]:
    """Unlock a lesson"""
    lesson = get_lesson_by_id(db, lesson_id)
    if lesson:
        lesson.is_locked = False
        db.commit()
        db.refresh(lesson)
    return lesson

def get_exercise_by_id(db: Session, exercise_id: int) -> Optional[Exercise]:
    """Get exercise by ID"""
    return db.query(Exercise).filter(Exercise.id == exercise_id).first()

def get_exercises_by_lesson(db: Session, lesson_id: int) -> List[Exercise]:
    """Get all exercises for a lesson"""
    return db.query(Exercise).filter(Exercise.lesson_id == lesson_id).order_by(Exercise.order).all()

def create_exercise(db: Session, exercise: ExerciseCreate) -> Exercise:
    """Create new exercise"""
    db_exercise = Exercise(**exercise.dict())
    db.add(db_exercise)
    db.commit()
    db.refresh(db_exercise)
    return db_exercise

def get_next_lesson(db: Session, course_id: int, current_order: int) -> Optional[Lesson]:
    """Get the next lesson in sequence"""
    return db.query(Lesson).filter(
        Lesson.course_id == course_id,
        Lesson.order > current_order
    ).order_by(Lesson.order).first()