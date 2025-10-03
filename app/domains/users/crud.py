from sqlalchemy.orm import Session
from typing import Optional
from app.domains.users.models import User
from app.domains.users.schemas import UserCreate, UserUpdate
from app.core.security import get_password_hash

def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """Get user by ID"""
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Get user by email"""
    return db.query(User).filter(User.email == email).first()

def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """Get user by username"""
    return db.query(User).filter(User.username == username).first()

def create_user(db: Session, user: UserCreate) -> User:
    """Create new user"""
    db_user = User(
        email=user.email,
        username=user.username,
        hashed_password=get_password_hash(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    """Update user profile"""
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    update_data = user_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int) -> bool:
    """Delete user account"""
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return False
    
    db.delete(db_user)
    db.commit()
    return True

def update_user_xp(db: Session, user_id: int, xp_gain: int) -> Optional[User]:
    """Add XP to user"""
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    db_user.total_xp += xp_gain
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_user_email(db: Session, user_id: int) -> Optional[User]:
    """Mark user email as verified"""
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    db_user.is_verified = True
    db.commit()
    db.refresh(db_user)
    return db_user

def get_leaderboard(db: Session, limit: int = 50):
    """Get top users by XP"""
    return db.query(User).filter(User.is_active == True).order_by(User.total_xp.desc()).limit(limit).all()