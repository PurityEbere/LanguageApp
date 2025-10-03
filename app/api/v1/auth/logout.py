from fastapi import APIRouter, Depends
from app.api.deps import get_current_user
from app.domains.users.models import User

router = APIRouter()

@router.post("/logout")
def logout(current_user: User = Depends(get_current_user)):
    """Logout user (client should delete tokens)"""
    # In a stateless JWT system, logout is handled client-side
    # Optionally, implement token blacklisting with Redis here
    return {
        "message": "Successfully logged out",
        "user_id": current_user.id
    }