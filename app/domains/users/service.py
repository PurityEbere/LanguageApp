from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from app.domains.users import crud
from app.domains.users.schemas import UserCreate, UserUpdate
from app.domains.users.models import User
from fastapi import HTTPException, status

class UserService:
    """Business logic for user operations"""
    
    @staticmethod
    def register_user(db: Session, user_data: UserCreate) -> User:
        """Register a new user"""
        # Check if email already exists
        if crud.get_user_by_email(db, user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Check if username already exists
        if crud.get_user_by_username(db, user_data.username):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken"
            )
        
        # Create user
        return crud.create_user(db, user_data)
    
    @staticmethod
    def get_user_profile(db: Session, user_id: int) -> User:
        """Get user profile"""
        user = crud.get_user_by_id(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user
    

     
    @staticmethod
    def update_profile(db: Session, user_id: int, update_data: UserUpdate) -> User:
        """Update user profile"""
        user = crud.update_user(db, user_id, update_data)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user
    @staticmethod
    def onboard_user(db: Session, email: int, onboarding_data: dict) -> User:
        """Onboard user with additional data"""
        user = crud.get_user_by_email(db, email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Example onboarding logic (can be customized)
        for key, value in onboarding_data.items():
            setattr(user, key, value)
        
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def delete_account(db: Session, user_id: int) -> bool:
        """Delete user account"""
        success = crud.delete_user(db, user_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return True
    
    @staticmethod
    def award_xp(db: Session, user_id: int, xp_amount: int, reason: str = "") -> User:
        """Award XP to user"""
        user = crud.update_user_xp(db, user_id, xp_amount)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user
    
    @staticmethod
    def update_last_login(db: Session, user_id: int) -> User:
        """Update user's last login timestamp"""
        user = crud.get_user_by_id(db, user_id)
        if user:
            user.last_login = datetime.utcnow()
            db.commit()
            db.refresh(user)
        return user