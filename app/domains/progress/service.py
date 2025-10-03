from sqlalchemy.orm import Session
from typing import Optional, List, Dict
from datetime import date, datetime
from app.domains.progress.crud import ProgressCRUD
from app.domains.progress.models import Achievement, UserProgress


class ProgressService:
    
    @staticmethod
    def update_user_progress(db: Session, user_id: int, xp_earned: int) -> Dict:
        """
        Update user progress after completing a lesson
        - Update XP and level
        - Update streak
        - Update daily goal
        - Check for achievements
        - Update leaderboard
        """
        # Update XP and level
        progress = ProgressCRUD.update_xp(db, user_id, xp_earned)
        old_level = progress.level
        
        # Update streak
        progress = ProgressCRUD.update_streak(db, user_id)
        
        # Increment lessons completed
        progress = ProgressCRUD.increment_lessons_completed(db, user_id)
        
        # Update daily goal
        daily_goal = ProgressCRUD.update_daily_goal_progress(
            db, user_id, xp_earned=xp_earned, lessons_completed=1
        )
        
        # Update leaderboard entries
        ProgressCRUD.update_leaderboard_entry(db, user_id, xp_earned, "weekly")
        ProgressCRUD.update_leaderboard_entry(db, user_id, xp_earned, "monthly")
        
        # Check for new achievements
        newly_unlocked = ProgressService.check_and_unlock_achievements(db, user_id)
        
        # Check for level up
        new_level = progress.level
        level_up = new_level > old_level
        
        return {
            "xp_earned": xp_earned,
            "total_xp": progress.total_xp,
            "level": progress.level,
            "level_up": level_up,
            "current_streak": progress.current_streak,
            "daily_goal_completed": daily_goal.is_completed,
            "daily_goal_progress": {
                "xp": f"{daily_goal.xp_earned}/{daily_goal.xp_goal}",
                "lessons": f"{daily_goal.lessons_completed}/{daily_goal.lessons_goal}"
            },
            "achievements_unlocked": len(newly_unlocked),
            "new_achievements": [
                {"name": a.achievement.name, "icon": a.achievement.icon} 
                for a in newly_unlocked
            ]
        }
    
    @staticmethod
    def check_and_unlock_achievements(db: Session, user_id: int) -> List:
        """
        Check user's progress against achievement requirements
        and unlock any newly earned achievements
        """
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            return []
        
        all_achievements = ProgressCRUD.get_all_achievements(db)
        user_achievements = ProgressCRUD.get_user_achievements(db, user_id)
        unlocked_ids = {ua.achievement_id for ua in user_achievements}
        
        newly_unlocked = []
        
        for achievement in all_achievements:
            if achievement.id in unlocked_ids:
                continue  # Already unlocked
            
            should_unlock = False
            
            # Check different achievement types
            if achievement.achievement_type == "streak":
                should_unlock = progress.current_streak >= achievement.requirement_value
            
            elif achievement.achievement_type == "xp":
                should_unlock = progress.total_xp >= achievement.requirement_value
            
            elif achievement.achievement_type == "lessons":
                should_unlock = progress.total_lessons_completed >= achievement.requirement_value
            
            elif achievement.achievement_type == "level":
                should_unlock = progress.level >= achievement.requirement_value
            
            elif achievement.achievement_type == "course_completion":
                # Check if user completed required number of courses
                from app.domains.courses.models import CourseEnrollment, Unit, Lesson, LessonCompletion
                completed_courses = db.query(CourseEnrollment).filter(
                    CourseEnrollment.user_id == user_id
                ).count()
                # This is simplified; you'd need to check actual completion percentage
                should_unlock = completed_courses >= achievement.requirement_value
            
            if should_unlock:
                unlocked = ProgressCRUD.unlock_achievement(db, user_id, achievement.id)
                if unlocked:
                    newly_unlocked.append(unlocked)
        
        return newly_unlocked
    
    @staticmethod
    def get_user_dashboard(db: Session, user_id: int) -> Dict:
        """
        Get comprehensive dashboard data for user
        """
        # Get basic stats
        stats = ProgressCRUD.get_user_statistics(db, user_id)
        
        # Get today's goal
        daily_goal = ProgressCRUD.get_daily_goal(db, user_id)
        
        # Get recent achievements
        recent_achievements = ProgressCRUD.get_user_achievements(db, user_id)[:5]
        
        # Get leaderboard position
        weekly_leaderboard = ProgressCRUD.get_leaderboard(db, "weekly", limit=100)
        user_rank = None
        for idx, entry in enumerate(weekly_leaderboard, 1):
            if entry.user_id == user_id:
                user_rank = idx
                break
        
        return {
            "stats": stats,
            "daily_goal": {
                "xp_goal": daily_goal.xp_goal if daily_goal else 50,
                "xp_earned": daily_goal.xp_earned if daily_goal else 0,
                "lessons_goal": daily_goal.lessons_goal if daily_goal else 5,
                "lessons_completed": daily_goal.lessons_completed if daily_goal else 0,
                "is_completed": daily_goal.is_completed if daily_goal else False
            } if daily_goal else None,
            "recent_achievements": [
                {
                    "name": ua.achievement.name,
                    "description": ua.achievement.description,
                    "icon": ua.achievement.icon,
                    "unlocked_at": ua.unlocked_at
                }
                for ua in recent_achievements
            ],
            "leaderboard_rank": user_rank,
            "streak_info": {
                "current": stats["current_streak"],
                "longest": stats["longest_streak"],
                "is_active": stats["last_activity_date"] == date.today() if stats.get("last_activity_date") else False
            }
        }
    
    @staticmethod
    def set_daily_goal(
        db: Session, 
        user_id: int, 
        xp_goal: int, 
        lessons_goal: int
    ) -> Dict:
        """Set or update user's daily goal"""
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            progress = ProgressCRUD.create_user_progress(db, user_id)
        
        # Check if goal exists for today
        existing_goal = ProgressCRUD.get_daily_goal(db, user_id)
        
        if existing_goal:
            existing_goal.xp_goal = xp_goal
            existing_goal.lessons_goal = lessons_goal
            db.commit()
            db.refresh(existing_goal)
            goal = existing_goal
        else:
            goal = ProgressCRUD.create_daily_goal(
                db, user_id, progress.id, xp_goal, lessons_goal
            )
        
        return {
            "xp_goal": goal.xp_goal,
            "lessons_goal": goal.lessons_goal,
            "message": "Daily goal updated successfully"
        }
    
    @staticmethod
    def get_learning_insights(db: Session, user_id: int) -> Dict:
        """
        Generate learning insights and recommendations
        """
        from datetime import timedelta
        from app.domains.progress.models import PracticeSession, DailyGoal
        
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            return {"message": "No learning data available yet"}
        
        # Get last 7 days of activity
        seven_days_ago = date.today() - timedelta(days=7)
        recent_goals = db.query(DailyGoal).filter(
            DailyGoal.user_id == user_id,
            DailyGoal.goal_date >= seven_days_ago
        ).all()
        
        # Calculate weekly stats
        weekly_xp = sum(g.xp_earned for g in recent_goals)
        weekly_lessons = sum(g.lessons_completed for g in recent_goals)
        days_active = len([g for g in recent_goals if g.xp_earned > 0])
        
        # Get practice patterns
        recent_sessions = db.query(PracticeSession).filter(
            PracticeSession.user_id == user_id,
            PracticeSession.started_at >= datetime.now() - timedelta(days=30)
        ).all()
        
        if recent_sessions:
            avg_session_duration = sum(s.duration_seconds for s in recent_sessions) / len(recent_sessions) / 60
            avg_accuracy = sum(s.average_accuracy for s in recent_sessions) / len(recent_sessions)
        else:
            avg_session_duration = 0
            avg_accuracy = 0
        
        # Generate recommendations
        recommendations = []
        
        if progress.current_streak == 0:
            recommendations.append("Start a new streak today! Practice at least one lesson.")
        elif progress.current_streak < 7:
            recommendations.append(f"Keep it up! You're {7 - progress.current_streak} days away from a 7-day streak.")
        
        if days_active < 5:
            recommendations.append("Try to practice at least 5 days a week for better retention.")
        
        if avg_accuracy < 70:
            recommendations.append("Consider reviewing previous lessons to improve accuracy.")
        
        if weekly_lessons < 10:
            recommendations.append("Aim for at least 10 lessons per week for steady progress.")
        
        return {
            "weekly_summary": {
                "xp_earned": weekly_xp,
                "lessons_completed": weekly_lessons,
                "days_active": days_active,
                "consistency_rate": round((days_active / 7) * 100, 1)
            },
            "practice_patterns": {
                "avg_session_duration_minutes": round(avg_session_duration, 1),
                "avg_accuracy_percentage": round(avg_accuracy, 1),
                "total_sessions": len(recent_sessions)
            },
            "recommendations": recommendations,
            "next_milestone": ProgressService._get_next_milestone(progress)
        }
    
    @staticmethod
    def _get_next_milestone(progress: UserProgress) -> Dict:
        """Determine the next milestone for the user"""
        milestones = []
        
        # XP milestones
        xp_milestones = [100, 500, 1000, 2500, 5000, 10000]
        for milestone in xp_milestones:
            if progress.total_xp < milestone:
                milestones.append({
                    "type": "xp",
                    "target": milestone,
                    "current": progress.total_xp,
                    "remaining": milestone - progress.total_xp
                })
                break
        
        # Streak milestones
        streak_milestones = [7, 14, 30, 60, 100]
        for milestone in streak_milestones:
            if progress.current_streak < milestone:
                milestones.append({
                    "type": "streak",
                    "target": milestone,
                    "current": progress.current_streak,
                    "remaining": milestone - progress.current_streak
                })
                break
        
        # Lesson milestones
        lesson_milestones = [10, 25, 50, 100, 250, 500]
        for milestone in lesson_milestones:
            if progress.total_lessons_completed < milestone:
                milestones.append({
                    "type": "lessons",
                    "target": milestone,
                    "current": progress.total_lessons_completed,
                    "remaining": milestone - progress.total_lessons_completed
                })
                break
        
        return milestones[0] if milestones else None
    
    @staticmethod
    def seed_default_achievements(db: Session) -> List[Achievement]:
        """Create default achievements for the platform"""
        default_achievements = [
            # Streak achievements
            Achievement(
                name="First Steps",
                description="Complete your first lesson",
                icon="🎯",
                achievement_type="lessons",
                requirement_value=1,
                xp_reward=10
            ),
            Achievement(
                name="Week Warrior",
                description="Maintain a 7-day learning streak",
                icon="🔥",
                achievement_type="streak",
                requirement_value=7,
                xp_reward=50
            ),
            Achievement(
                name="Streak Master",
                description="Maintain a 30-day learning streak",
                icon="⚡",
                achievement_type="streak",
                requirement_value=30,
                xp_reward=200
            ),
            # XP achievements
            Achievement(
                name="Rising Star",
                description="Earn 500 total XP",
                icon="⭐",
                achievement_type="xp",
                requirement_value=500,
                xp_reward=50
            ),
            Achievement(
                name="Language Champion",
                description="Earn 5000 total XP",
                icon="🏆",
                achievement_type="xp",
                requirement_value=5000,
                xp_reward=250
            ),
            # Lesson achievements
            Achievement(
                name="Dedicated Learner",
                description="Complete 50 lessons",
                icon="📚",
                achievement_type="lessons",
                requirement_value=50,
                xp_reward=100
            ),
            Achievement(
                name="Century Club",
                description="Complete 100 lessons",
                icon="💯",
                achievement_type="lessons",
                requirement_value=100,
                xp_reward=200
            ),
            # Level achievements
            Achievement(
                name="Level 5 Reached",
                description="Reach level 5",
                icon="🎖️",
                achievement_type="level",
                requirement_value=5,
                xp_reward=75
            ),
            Achievement(
                name="Level 10 Master",
                description="Reach level 10",
                icon="👑",
                achievement_type="level",
                requirement_value=10,
                xp_reward=150
            )
        ]
        
        for achievement in default_achievements:
            existing = db.query(Achievement).filter(
                Achievement.name == achievement.name
            ).first()
            if not existing:
                db.add(achievement)
        
        db.commit()
        return default_achievements