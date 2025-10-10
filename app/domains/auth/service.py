from sqlalchemy.orm import Session
from datetime import timedelta
from fastapi import HTTPException, status
from jose import JWTError
from app.core.security import (
    verify_password, 
    get_password_hash,
    create_access_token, 
    create_refresh_token,
    decode_token,
    create_verification_token,
    create_password_reset_token
)
from app.domains.users import crud
from app.domains.users.models import User
from app.utils.email import send_verification_email, send_password_reset_email

class AuthService:
    """Authentication and authorization business logic"""
    
    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> User:
        """Authenticate user with email and password"""
        user = crud.get_user_by_email(db, email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        
        if not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Account is inactive"
            )
        
        return user
    
    @staticmethod
    def create_tokens(user_id: int, username: str) -> dict:
        """Create access and refresh tokens"""
        access_token = create_access_token(data={"sub": str(user_id), "username": username})
        refresh_token = create_refresh_token(data={"sub": str(user_id)})
        
        
        cache_manager.set_refresh_token(user_id, refresh_token, usage_count=0)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
    
    @staticmethod
    def refresh_access_token(db: Session, refresh_token: str) -> str:
        """Generate new access token from refresh token"""
        try:
            payload = decode_token(refresh_token)
            if payload.get("type") != "refresh":
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token type"
                )
            
            user_id = int(payload.get("sub"))
            
            
            cached_token = cache_manager.get_refresh_token(user_id)
            if not cached_token or cached_token["token"] != refresh_token:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid or expired refresh token"
                )
            
    
            usage_count = cached_token.get("usage_count", 0)
            if usage_count >= 5:
                cache_manager.delete_refresh_token(user_id)
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Refresh token usage limit exceeded. Please login again."
                )
            
            user = crud.get_user_by_id(db, user_id)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="User not found"
                )
            
            
            cache_manager.set_refresh_token(user_id, refresh_token, usage_count=usage_count + 1)
            
            return create_access_token(data={"sub": str(user_id), "username": user.username})
        
        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token"
            )
    
    @staticmethod
    def send_verification_email_token(email: str):
        """Generate and send verification email"""
        token = create_verification_token(email)
        send_verification_email(email, token)
        return {"message": "Verification email sent"}
    
    @staticmethod
    def verify_email_token(db: Session, token: str) -> User:
        """Verify email with token"""
        try:
            payload = decode_token(token)
            if payload.get("type") != "verification":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid token type"
                )
            
            email = payload.get("email")
            user = crud.get_user_by_email(db, email)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )
            
            return crud.verify_user_email(db, user.id)
        
        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired token"
            )
    
    @staticmethod
    def send_password_reset(email: str):
        """Generate and send password reset email"""
        token = create_password_reset_token(email)
        send_password_reset_email(email, token)
        return {"message": "Password reset email sent"}
    
    @staticmethod
    def reset_password(db: Session, token: str, new_password: str) -> User:
        """Reset password with token"""
        try:
            payload = decode_token(token)
            if payload.get("type") != "password_reset":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid token type"
                )
            
            email = payload.get("email")
            user = crud.get_user_by_email(db, email)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )
            
            user.hashed_password = get_password_hash(new_password)
            db.commit()
            db.refresh(user)
            return user
        
        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired token"
            )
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
        # if crud.get_user_by_username(db, user_data.username):
        #     raise HTTPException(
        #         status_code=status.HTTP_400_BAD_REQUEST,
        #         detail="Username already taken"
        #     )
        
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
    
    
    

    
    
    # Duplicate tables.  each table should be unique
    
    # @staticmethod
    # def delete_account(db: Session, user_id: int) -> bool:
    #     """Delete user account"""
    #     success = crud.delete_user(db, user_id)
    #     if not success:
    #         raise HTTPException(
    #             status_code=status.HTTP_404_NOT_FOUND,
    #             detail="User not found"
    #         )
    #     return True
    
    # @staticmethod
    # def award_xp(db: Session, user_id: int, xp_amount: int, reason: str = "") -> User:
    #     """Award XP to user"""
    #     user = crud.update_user_xp(db, user_id, xp_amount)
    #     if not user:
    #         raise HTTPException(
    #             status_code=status.HTTP_404_NOT_FOUND,
    #             detail="User not found"
    #         )
    #     return user
    
    # @staticmethod
    # def update_last_login(db: Session, user_id: int) -> User:
    #     """Update user's last login timestamp"""
    #     user = crud.get_user_by_id(db, user_id)
    #     if user:
    #         user.last_login = datetime.utcnow()
    #         db.commit()
    #         db.refresh(user)
    #     return user