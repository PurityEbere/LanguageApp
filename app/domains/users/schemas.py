from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from app.core.constants import UserRole


# Base user fields
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None


# ✅ For registration
class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

    model_config = {"from_attributes": True}


# ✅ For login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ✅ Response after login/register
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    username: Optional[str]
    # full_name: Optional[str]
    profile_picture: Optional[str]
    bio: Optional[str]
    total_xp: int
    lingots: int
    current_streak: int
    longest_streak: int
    daily_goal: int
    is_verified: bool

    model_config = {"from_attributes": True}


# ✅ For updating profile
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    bio: Optional[str] = None
    profile_picture: Optional[str] = None
    daily_goal: Optional[int] = Field(None, ge=10, le=200)


# User stored in DB
class UserInDB(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    role: UserRole
    total_xp: int
    lingots: int
    current_streak: int
    longest_streak: int
    daily_goal: int
    native_language: str
    created_at: datetime

    model_config = {"from_attributes": True}


# Extended profile response
class UserProfile(UserResponse):
    native_language: str
    created_at: datetime

    model_config = {"from_attributes": True}
