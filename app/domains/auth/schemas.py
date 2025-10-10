from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# ---- Base User Schema ----
class UserBase(BaseModel):
    email: EmailStr
    Password: str


# ---- Create User ----
class UserCreate(UserBase):
    password: str
    confirm_password: str
    email: EmailStr 


# ---- Response User ----
class UserResponse(BaseModel):
    id: int
    email: str
    username: Optional[str] = None
    is_active: bool
    is_verified: bool

    model_config = {"from_attributes": True}  # Pydantic v2 ORM support

class BaseResponse(BaseModel):
    status: str
    message: str

class DataResponse(BaseResponse):
    data: Optional[any] = None

    model_config = {
        "arbitrary_types_allowed": True
    }


# ---- Auth Schemas ----
class UserLogin(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user_id: int
    username: str


class TokenRefreshRequest(BaseModel):
    refresh_token: str


class TokenRefreshResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ProfileSetupRequest(BaseModel):
    language_spoken: Optional[str] = None
    language_learning: Optional[str] = None
    daily_goal: Optional[str] = None
    learning_reason: Optional[str] = None

# ---- Password & Email Verification ----
class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=8)


class PasswordResetRequest(BaseModel):
    email: EmailStr


class PasswordResetConfirm(BaseModel):
    token: str
    new_password: str = Field(..., min_length=8)


class VerifyEmailRequest(BaseModel):
    token: str


class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=8)
