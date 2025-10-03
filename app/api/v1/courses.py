from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.api.deps import get_current_user
from app.domains.users.models import User
from app.domains.courses.schemas import (
    CourseResponse, 
    CourseDetail, 
    LessonDetail,
    ExerciseAttempt,
    ExerciseResult,
    LessonComplete
)
from app.domains.courses.service import CourseService
from app.domains.progress.service import ProgressService
from app.domains.users.service import UserService

router = APIRouter()

@router.get("/", response_model=List[CourseResponse])
def get_courses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all available courses"""
    return CourseService.get_available_courses(db)

@router.get("/{course_id}", response_model=CourseDetail)
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get course details with lessons"""
    return CourseService.get_course_details(db, course_id)

@router.get("/{course_id}/lessons/{lesson_id}", response_model=LessonDetail)
def get_lesson(
    course_id: int,
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get lesson with exercises"""
    # Start or resume progress
    ProgressService.start_lesson(db, current_user.id, course_id, lesson_id)
    
    return CourseService.get_lesson_content(db, lesson_id, current_user.id)

@router.post("/exercises/check", response_model=ExerciseResult)
def check_exercise(
    attempt: ExerciseAttempt,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Check exercise answer"""
    result = CourseService.check_exercise_answer(db, attempt.exercise_id, attempt.user_answer)
    
    # Record attempt
    ProgressService.record_exercise(
        db, 
        current_user.id, 
        attempt.exercise_id,
        attempt.user_answer,
        result.is_correct,
        0  # time_taken - can be added to ExerciseAttempt schema
    )
    
    # Award XP if correct
    if result.is_correct:
        UserService.award_xp(db, current_user.id, result.xp_earned)
    
    return result

@router.post("/lessons/complete")
def complete_lesson(
    completion: LessonComplete,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Mark lesson as complete"""
    # Update progress
    progress_result = ProgressService.complete_lesson(
        db, 
        current_user.id, 
        completion.lesson_id,
        completion.score,
        completion.time_spent
    )
    
    # Complete lesson and unlock next
    lesson_result = CourseService.complete_lesson(
        db, 
        completion.lesson_id, 
        current_user.id,
        completion.score
    )
    
    # Award XP
    UserService.award_xp(db, current_user.id, lesson_result["xp_earned"])
    
    return {
        **lesson_result,
        **progress_result
    }