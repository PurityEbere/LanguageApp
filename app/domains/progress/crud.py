from sqlalchemy.orm import Session
from sqlalchemy import desc, and_, func
from typing import Optional, List
from datetime import date, datetime, timedelta
from app.domains.progress.models import (
    UserProgress, DailyGoal, Achievement, UserAchievement, 
    LeaderboardEntry, PracticeSession
)


class ProgressCRUD:
    """CRUD operations for user progress tracking"""
    
    @staticmethod
    def get_user_progress(db: Session, user_id: int) -> Optional[UserProgress]:
        """Get user's overall progress record"""
        return db.query(UserProgress).filter(UserProgress.user_id == user_id).first()
    
    @staticmethod
    def create_user_progress(db: Session, user_id: int) -> UserProgress:
        """Create initial progress record for new user"""
        progress = UserProgress(
            user_id=user_id,
            total_xp=0,
            level=1,
            current_streak=0,
            longest_streak=0
        )
        db.add(progress)
        db.commit()
        db.refresh(progress)
        return progress
    
    @staticmethod
    def update_xp(db: Session, user_id: int, xp_amount: int) -> UserProgress:
        """Add XP to user's total"""
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            progress = ProgressCRUD.create_user_progress(db, user_id)
        
        progress.total_xp += xp_amount
        progress.updated_at = datetime.utcnow()
        
        # Calculate new level (every 500 XP = 1 level)
        new_level = (progress.total_xp // 500) + 1
        progress.level = new_level
        
        db.commit()
        db.refresh(progress)
        return progress
    
    @staticmethod
    def update_streak(db: Session, user_id: int) -> UserProgress:
        """Update user's learning streak"""
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            progress = ProgressCRUD.create_user_progress(db, user_id)
        
        today = date.today()
        
        if progress.last_activity_date:
            days_diff = (today - progress.last_activity_date).days
            
            if days_diff == 0:
                # Already practiced today
                pass
            elif days_diff == 1:
                # Consecutive day
                progress.current_streak += 1
            else:
                # Streak broken
                progress.current_streak = 1
        else:
            # First activity
            progress.current_streak = 1
        
        # Update longest streak
        if progress.current_streak > progress.longest_streak:
            progress.longest_streak = progress.current_streak
        
        progress.last_activity_date = today
        progress.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(progress)
        return progress
    
    @staticmethod
    def increment_lessons_completed(db: Session, user_id: int) -> UserProgress:
        """Increment total lessons completed count"""
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            progress = ProgressCRUD.create_user_progress(db, user_id)
        
        progress.total_lessons_completed += 1
        progress.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(progress)
        return progress
    
    # === DAILY GOALS ===
    
    @staticmethod
    def get_daily_goal(db: Session, user_id: int, goal_date: date = None) -> Optional[DailyGoal]:
        """Get daily goal for specific date (defaults to today)"""
        if goal_date is None:
            goal_date = date.today()
        
        return db.query(DailyGoal).filter(
            DailyGoal.user_id == user_id,
            DailyGoal.goal_date == goal_date
        ).first()
    
    @staticmethod
    def create_daily_goal(
        db: Session, 
        user_id: int, 
        progress_id: int,
        xp_goal: int = 50,
        lessons_goal: int = 5,
        goal_date: date = None
    ) -> DailyGoal:
        """Create daily goal for user"""
        if goal_date is None:
            goal_date = date.today()
        
        daily_goal = DailyGoal(
            user_id=user_id,
            progress_id=progress_id,
            goal_date=goal_date,
            xp_goal=xp_goal,
            lessons_goal=lessons_goal
        )
        db.add(daily_goal)
        db.commit()
        db.refresh(daily_goal)
        return daily_goal
    
    @staticmethod
    def update_daily_goal_progress(
        db: Session, 
        user_id: int, 
        xp_earned: int = 0,
        lessons_completed: int = 0
    ) -> DailyGoal:
        """Update today's goal progress"""
        goal = ProgressCRUD.get_daily_goal(db, user_id)
        
        if not goal:
            # Create goal if doesn't exist
            progress = ProgressCRUD.get_user_progress(db, user_id)
            goal = ProgressCRUD.create_daily_goal(db, user_id, progress.id)
        
        goal.xp_earned += xp_earned
        goal.lessons_completed += lessons_completed
        
        # Check if goal is completed
        if goal.xp_earned >= goal.xp_goal and goal.lessons_completed >= goal.lessons_goal:
            if not goal.is_completed:
                goal.is_completed = True
                goal.completed_at = datetime.utcnow()
        
        db.commit()
        db.refresh(goal)
        return goal
    
    # === ACHIEVEMENTS ===
    
    @staticmethod
    def get_all_achievements(db: Session) -> List[Achievement]:
        """Get all active achievements"""
        return db.query(Achievement).filter(Achievement.is_active == True).all()
    
    @staticmethod
    def get_user_achievements(db: Session, user_id: int) -> List[UserAchievement]:
        """Get all achievements unlocked by user"""
        return db.query(UserAchievement).filter(
            UserAchievement.user_id == user_id
        ).order_by(desc(UserAchievement.unlocked_at)).all()
    
    @staticmethod
    def unlock_achievement(
        db: Session, 
        user_id: int, 
        achievement_id: int
    ) -> Optional[UserAchievement]:
        """Unlock an achievement for user"""
        # Check if already unlocked
        existing = db.query(UserAchievement).filter(
            UserAchievement.user_id == user_id,
            UserAchievement.achievement_id == achievement_id
        ).first()
        
        if existing:
            return existing
        
        progress = ProgressCRUD.get_user_progress(db, user_id)
        if not progress:
            return None
        
        user_achievement = UserAchievement(
            user_id=user_id,
            progress_id=progress.id,
            achievement_id=achievement_id,
            unlocked_at=datetime.utcnow()
        )
        
        db.add(user_achievement)
        
        # Award XP for achievement
        achievement = db.query(Achievement).filter(Achievement.id == achievement_id).first()
        if achievement and achievement.xp_reward > 0:
            ProgressCRUD.update_xp(db, user_id, achievement.xp_reward)
        
        db.commit()
        db.refresh(user_achievement)
        return user_achievement
    
    # === LEADERBOARD ===
    
    @staticmethod
    def get_leaderboard(
        db: Session, 
        period_type: str = "weekly",
        limit: int = 100
    ) -> List[LeaderboardEntry]:
        """Get leaderboard rankings for specified period"""
        today = date.today()
        
        if period_type == "weekly":
            period_start = today - timedelta(days=today.weekday())
        elif period_type == "monthly":
            period_start = today.replace(day=1)
        else:  # all_time
            period_start = date(2020, 1, 1)
        
        return db.query(LeaderboardEntry).filter(
            LeaderboardEntry.period_type == period_type,
            LeaderboardEntry.period_start >= period_start
        ).order_by(desc(LeaderboardEntry.xp_earned)).limit(limit).all()
    
    @staticmethod
    def update_leaderboard_entry(
        db: Session,
        user_id: int,
        xp_earned: int,
        period_type: str = "weekly"
    ) -> LeaderboardEntry:
        """Update or create leaderboard entry for user"""
        today = date.today()
        
        if period_type == "weekly":
            period_start = today - timedelta(days=today.weekday())
            period_end = period_start + timedelta(days=6)
        elif period_type == "monthly":
            period_start = today.replace(day=1)
            # Get last day of month
            next_month = today.replace(day=28) + timedelta(days=4)
            period_end = next_month - timedelta(days=next_month.day)
        else:
            period_start = date(2020, 1, 1)
            period_end = today
        
        entry = db.query(LeaderboardEntry).filter(
            LeaderboardEntry.user_id == user_id,
            LeaderboardEntry.period_type == period_type,
            LeaderboardEntry.period_start == period_start
        ).first()
        
        if entry:
            entry.xp_earned += xp_earned
            entry.updated_at = datetime.utcnow()
        else:
            entry = LeaderboardEntry(
                user_id=user_id,
                period_type=period_type,
                period_start=period_start,
                period_end=period_end,
                xp_earned=xp_earned
            )
            db.add(entry)
        
        db.commit()
        db.refresh(entry)
        return entry
    
    # === PRACTICE SESSIONS ===
    
    @staticmethod
    def start_practice_session(
        db: Session, 
        user_id: int, 
        course_id: int
    ) -> PracticeSession:
        """Start a new practice session"""
        session = PracticeSession(
            user_id=user_id,
            course_id=course_id,
            started_at=datetime.utcnow()
        )
        db.add(session)
        db.commit()
        db.refresh(session)
        return session
    
    @staticmethod
    def end_practice_session(
        db: Session,
        session_id: int,
        lessons_completed: int,
        xp_earned: int,
        average_accuracy: int
    ) -> PracticeSession:
        """End practice session and record stats"""
        session = db.query(PracticeSession).filter(PracticeSession.id == session_id).first()
        
        if session:
            session.ended_at = datetime.utcnow()
            session.duration_seconds = int((session.ended_at - session.started_at).total_seconds())
            session.lessons_completed = lessons_completed
            session.xp_earned = xp_earned
            session.average_accuracy = average_accuracy
            
            db.commit()
            db.refresh(session)
        
        return session
    
    @staticmethod
    def get_user_statistics(db: Session, user_id: int) -> dict:
        """Get comprehensive user statistics"""
        progress = ProgressCRUD.get_user_progress(db, user_id)
        
        if not progress:
            return {
                "total_xp": 0,
                "level": 1,
                "current_streak": 0,
                "longest_streak": 0,
                "total_lessons_completed": 0,
                "achievements_unlocked": 0,
                "daily_goal_completion_rate": 0.0
            }
        
        # Get achievements count
        achievements_count = db.query(UserAchievement).filter(
            UserAchievement.user_id == user_id
        ).count()
        
        # Get daily goal completion rate (last 30 days)
        thirty_days_ago = date.today() - timedelta(days=30)
        total_goals = db.query(DailyGoal).filter(
            DailyGoal.user_id == user_id,
            DailyGoal.goal_date >= thirty_days_ago
        ).count()
        
        completed_goals = db.query(DailyGoal).filter(
            DailyGoal.user_id == user_id,
            DailyGoal.goal_date >= thirty_days_ago,
            DailyGoal.is_completed == True
        ).count()
        
        completion_rate = (completed_goals / total_goals * 100) if total_goals > 0 else 0.0
        
        return {
            "total_xp": progress.total_xp,
            "level": progress.level,
            "current_streak": progress.current_streak,
            "longest_streak": progress.longest_streak,
            "total_lessons_completed": progress.total_lessons_completed,
            "achievements_unlocked": achievements_count,
            "daily_goal_completion_rate": round(completion_rate, 2),
            "last_activity_date": progress.last_activity_date
        }