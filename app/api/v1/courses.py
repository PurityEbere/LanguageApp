from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.api.deps import get_current_user
from app.domains.users.models import User
from app.domains.courses.schemas import (
    CourseCreate,
    CourseEnroll,
    CourseResponse, 
    CourseDetail,
    EnrollmentResponse, 
    LessonDetail,
    ExerciseAttempt,
    ExerciseResult,
    LessonComplete,
    LessonResponseFull,
    ResponseSchema,
    UnitResponse
)
from app.domains.courses.service import CourseService
from app.domains.progress.service import ProgressService
from app.domains.users.service import UserService

router = APIRouter()

@router.get("/", response_model=ResponseSchema)
def get_courses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    """Get all available courses"""
    courses = CourseService.get_available_courses(db)
   

    return {
        "status": "success",
        "message": "Courses fetched successfully",
        "data": [CourseResponse.from_orm(course) for course in courses]
    }

@router.get("/{course_id}", response_model=ResponseSchema)
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get course details with lessons"""
    details = CourseService.get_course_details(db, course_id)
    return {
        "status": "success",
        "message": "Course details retrieved successfully",
        "data": CourseDetail.from_orm(details)
    }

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

@router.post("/enroll", response_model=ResponseSchema)
def enroll_course(
    body: CourseEnroll,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
): 
    course_id = body.course_id
    user_id = current_user.id

    course = CourseService.get_course(db, course_id)

    
    enrollment = CourseService.enroll_user_in_course(
        db,
        user_id,
        course_id
    )

    if not enrollment:
        raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Enrollment failed"
    )

    return {
        "status": "success",
        "message": "User enrolled successfully",
        "data": EnrollmentResponse.from_orm(enrollment)
    }

@router.post("/seed", status_code=status.HTTP_201_CREATED)
def seed_course(db: Session = Depends(get_db)):
    from app.data.hausa import course_data  # e.g., JSON in a file
    course = CourseService.create_full_course(db, course_data)
    return {
        "status": "success",
        "message": f"Course '{course.title}' successfully created.",
        "course_id": course.id,
        "language": course.language_name
    }


@router.get("/lessons/{lesson_id}", response_model=ResponseSchema)
def get_lesson_for_user(
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    lesson = CourseService.get_full_lesson_for_user(db, current_user.id, lesson_id)
    return {
        "status": "success",
        "message": "Lesson retrieved successfully",
        "data": LessonResponseFull.from_orm(lesson)
    }


@router.get("/units/{unit_id}", response_model=ResponseSchema)
def get_lesson_for_user(
    unit_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    unit = CourseService.get_unit(db, unit_id)
    return {
        "status": "success",
        "message": "Operation successful",
        "data": UnitResponse.from_orm(unit)
    }