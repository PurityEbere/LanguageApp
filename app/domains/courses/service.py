from fastapi import HTTPException, status
from sqlalchemy.orm import Session, selectinload, joinedload
from typing import Optional, List
from datetime import datetime, timedelta
from app.domains.courses.models import Bubble, Course, Step, Unit, Lesson, CourseEnrollment
from app.domains.courses.models import LessonCompletion
from app.domains.progress.service import ProgressService


class CourseService:
    """Business logic for course enrollment and progression"""
    
    @staticmethod
    def get_available_courses(db: Session) -> List[Course]:
        """Get all active courses"""
        return db.query(Course).all()
    
    @staticmethod
    def get_course_by_language(db: Session, language_code: str) -> Optional[Course]:
        """Get course by language code (e.g., 'yo', 'ha', 'ig')"""
        return db.query(Course).filter(
            Course.language_code == language_code,
            Course.is_active == True
        ).first()
    
    @staticmethod
    def get_course(db: Session, course_id: int) -> Optional[Course]:
        course = db.query(Course).filter(Course.id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        return course

    @staticmethod
    def get_unit(db: Session, unit_id: int) -> Optional[Course]:
        course = (
            db.query(Unit)
            .options(
                joinedload(Unit.lessons)  
            )
            .filter(Unit.id == unit_id)
            .first()
        )
        if not course:
            raise HTTPException(status_code=404, detail="Unit not found")

        return course

    @staticmethod
    def get_course_details(db: Session, course_id: int) -> Optional[Course]:
        course = (
            db.query(Course)
            .options(
                joinedload(Course.units)  
            )
            .filter(Course.id == course_id)
            .first()
        )

        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Course not found"
            )

        return course

    @staticmethod
    def enroll_user_in_course(
        db: Session, 
        user_id: int, 
        course_id: int
    ) -> CourseEnrollment:
        """
        Enroll a user in a course
        - Check if already enrolled
        - Create enrollment record
        - Unlock first unit
        """
        # Check existing enrollment
        existing = db.query(CourseEnrollment).filter(
            CourseEnrollment.user_id == user_id,
            CourseEnrollment.course_id == course_id,
            CourseEnrollment.is_active == True
        ).first()
        
        if existing:
            return existing
        
        # Get first unit
        first_unit = db.query(Unit).filter(
            Unit.course_id == course_id
        ).order_by(Unit.order_index).first()
        
        # Create enrollment
        enrollment = CourseEnrollment(
            user_id=user_id,
            course_id=course_id,
            current_unit_id=first_unit.id if first_unit else None,
            enrolled_at=datetime.utcnow()
        )
        
        db.add(enrollment)
        
        # Unlock first unit
        if first_unit:
            first_unit.is_locked = False
        
        db.commit()
        db.refresh(enrollment)
        
        return enrollment
    
    @staticmethod
    def get_user_enrollment(
        db: Session, 
        user_id: int, 
        course_id: int
    ) -> Optional[CourseEnrollment]:
        """Get user's enrollment for a specific course"""
        return db.query(CourseEnrollment).filter(
            CourseEnrollment.user_id == user_id,
            CourseEnrollment.course_id == course_id,
            CourseEnrollment.is_active == True
        ).first()
    
    @staticmethod
    def unlock_next_unit(
        db: Session, 
        user_id: int, 
        course_id: int,
        current_unit_id: int
    ) -> Optional[Unit]:
        """
        Unlock the next unit if user has enough XP
        Returns the newly unlocked unit or None
        """
        enrollment = CourseService.get_user_enrollment(db, user_id, course_id)
        if not enrollment:
            return None
        
        # Get current unit
        current_unit = db.query(Unit).filter(Unit.id == current_unit_id).first()
        if not current_unit:
            return None
        
        # Get next unit
        next_unit = db.query(Unit).filter(
            Unit.course_id == course_id,
            Unit.order_index == current_unit.order_index + 1
        ).first()
        
        if not next_unit:
            return None  # No more units
        
        # Check if user has enough XP
        if enrollment.total_xp >= next_unit.xp_required:
            next_unit.is_locked = False
            enrollment.current_unit_id = next_unit.id
            db.commit()
            db.refresh(next_unit)
            return next_unit
        
        return None
    
    @staticmethod
    def complete_lesson(
        db: Session,
        user_id: int,
        lesson_id: int,
        accuracy_percentage: int,
        time_spent_seconds: int
    ) -> LessonCompletion:
        """
        Mark a lesson as completed
        - Award XP
        - Update streak
        - Unlock next lesson/unit if applicable
        """
        lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
        if not lesson:
            raise ValueError("Lesson not found")
        
        # Check if already completed today
        today = datetime.utcnow().date()
        existing_completion = db.query(LessonCompletion).filter(
            LessonCompletion.user_id == user_id,
            LessonCompletion.lesson_id == lesson_id,
            LessonCompletion.completed_at >= datetime.combine(today, datetime.min.time())
        ).first()
        
        if existing_completion:
            # Update existing completion
            existing_completion.accuracy_percentage = accuracy_percentage
            existing_completion.time_spent_seconds = time_spent_seconds
            db.commit()
            return existing_completion
        
        # Calculate XP based on accuracy
        xp_earned = int(lesson.xp_reward * (accuracy_percentage / 100))
        
        # Create completion record
        completion = LessonCompletion(
            user_id=user_id,
            lesson_id=lesson_id,
            xp_earned=xp_earned,
            accuracy_percentage=accuracy_percentage,
            time_spent_seconds=time_spent_seconds,
            completed_at=datetime.utcnow()
        )
        
        db.add(completion)
        
        # Update enrollment XP and streak
        unit = lesson.unit
        course_id = unit.course_id
        enrollment = CourseService.get_user_enrollment(db, user_id, course_id)
        
        if enrollment:
            enrollment.total_xp += xp_earned
            
            # Update streak
            if enrollment.last_practice_date:
                days_diff = (datetime.utcnow().date() - enrollment.last_practice_date.date()).days
                if days_diff == 1:
                    enrollment.streak_days += 1
                elif days_diff > 1:
                    enrollment.streak_days = 1
            else:
                enrollment.streak_days = 1
            
            enrollment.last_practice_date = datetime.utcnow()
            
            # Try to unlock next unit
            CourseService.unlock_next_unit(db, user_id, course_id, unit.id)
        
        db.commit()
        db.refresh(completion)
        
        # Update user progress
        ProgressService.update_user_progress(db, user_id, xp_earned)
        
        return completion
    
    @staticmethod
    def get_course_progress(
        db: Session,
        user_id: int,
        course_id: int
    ) -> dict:
        """
        Get detailed course progress for a user
        Returns completion percentage, current unit, XP, etc.
        """
        enrollment = CourseService.get_user_enrollment(db, user_id, course_id)
        if not enrollment:
            return {
                "enrolled": False,
                "progress_percentage": 0,
                "total_xp": 0,
                "streak_days": 0
            }
        
        # Get total lessons in course
        course = db.query(Course).filter(Course.id == course_id).first()
        total_lessons = db.query(Lesson).join(Unit).filter(
            Unit.course_id == course_id
        ).count()
        
        # Get completed lessons
        completed_lessons = db.query(LessonCompletion).join(Lesson).join(Unit).filter(
            Unit.course_id == course_id,
            LessonCompletion.user_id == user_id
        ).count()
        
        progress_percentage = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
        
        return {
            "enrolled": True,
            "course_name": course.language_name,
            "progress_percentage": round(progress_percentage, 2),
            "total_xp": enrollment.total_xp,
            "streak_days": enrollment.streak_days,
            "completed_lessons": completed_lessons,
            "total_lessons": total_lessons,
            "current_unit_id": enrollment.current_unit_id,
            "last_practice_date": enrollment.last_practice_date
        }
    
    @staticmethod
    def get_unlocked_units(
        db: Session,
        course_id: int,
        user_id: int
    ) -> List[Unit]:
        """Get all unlocked units for a user in a course"""
        enrollment = CourseService.get_user_enrollment(db, user_id, course_id)
        if not enrollment:
            return []
        
        return db.query(Unit).filter(
            Unit.course_id == course_id,
            Unit.is_locked == False
        ).order_by(Unit.order_index).all()
    
    @staticmethod
    def get_lessons_by_unit(
        db: Session,
        unit_id: int
    ) -> List[Lesson]:
        """Get all lessons in a unit"""
        return db.query(Lesson).filter(
            Lesson.unit_id == unit_id,
            Lesson.is_active == True
        ).order_by(Lesson.order_index).all()


    @staticmethod
    def create_full_course(db: Session, course_data: dict):
        # 1️⃣ Create Course
        course = Course(
            language_code=course_data["language_code"],
            language_name=course_data["language_name"],
            title=course_data["title"],
            description=course_data.get("description", ""),
            is_active=True
        )
        db.add(course)
        db.flush()  # get course.id

        for unit_data in course_data.get("units", []):
            unit = Unit(
                course_id=course.id,
                title=unit_data["title"],
                order_index=unit_data["order_index"],
                xp_required=unit_data.get("xp_required", 0),
                is_locked=False
            )
            db.add(unit)
            db.flush()  # get unit.id

            # 3️⃣ Create Lessons
            for lesson_data in unit_data.get("lessons", []):
                lesson = Lesson(
                    unit_id=unit.id,
                    title=lesson_data["title"],
                    description=lesson_data.get("description"),
                    order_index=lesson_data.get("order_index", 1),
                    xp_reward=lesson_data.get("xp_reward", 10),
                    is_active=True
                )
                db.add(lesson)
                db.flush()  # get lesson.id

                # 4️⃣ Create Bubbles
                for bubble_data in lesson_data.get("bubbles", []):
                    bubble = Bubble(
                        lesson_id=lesson.id,
                        title=bubble_data["title"],
                        order_index=bubble_data.get("order_index", 1)
                    )
                    db.add(bubble)
                    db.flush()  # get bubble.id

                    # 5️⃣ Create Steps
                    for idx, step_data in enumerate(bubble_data.get("steps", []), start=1):
                        step = Step(
                            bubble_id=bubble.id,
                            step_type=step_data["type"],
                            order_index=idx,
                            title=step_data.get("title"),
                            question=step_data["question"],
                            audio_text=step_data.get("audioText"),
                            audio_url=step_data.get("audioUrl"),
                            options=step_data.get("options"),
                            pairs=step_data.get("pairs"),
                            data=step_data.get("data"),
                            answer=step_data.get("answer"),
                        )
                        db.add(step)

        db.commit()
        db.refresh(course)
        return course


    def get_full_lesson_for_user(db: Session, user_id: int, lesson_id: int):

        lesson = (
            db.query(Lesson)
            .options(
                selectinload(Lesson.bubbles).selectinload(Bubble.steps),
                selectinload(Lesson.unit).selectinload(Unit.course)
            )
            .filter(Lesson.id == lesson_id)
            .first()
        )

        if not lesson:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Lesson not found"
            )

        course_id = lesson.unit.course_id

        enrollment = (
            db.query(CourseEnrollment)
            .filter(
                CourseEnrollment.user_id == user_id,
                CourseEnrollment.course_id == course_id,
                CourseEnrollment.is_active == True
            )
            .first()
        )

        if not enrollment:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User not enrolled in this course"
            )

        if lesson.unit.is_locked:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unit is locked. Complete previous units to unlock this lesson."
            )

        return lesson