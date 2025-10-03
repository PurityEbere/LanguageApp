from fastapi import APIRouter
from app.core.constants import Language, LanguageLevel

router = APIRouter()

@router.get("/")
def get_available_languages():
    """Get list of available languages"""
    languages = [
        {
            "code": "Igbo",
            "name": "Asusu Igbo",
            "flag": "🇳🇬",
            "native_name": "Igbo"
        },
        {
            "code": "Yoruba",
            "name": "Yoruba",
            "flag": "🇳🇬",
            "native_name": "Ede Yoruba"
        },
        {
            "code": "Housa",
            "name": "Housa",
            "flag": "🇳🇬",
            "native_name": "Da Hausa"
        }
    ]
    return {"languages": languages}

@router.get("/levels")
def get_language_levels():
    """Get CEFR language levels"""
    levels = [
        {"code": "A1", "name": "Beginner", "description": "Basic phrases and expressions"},
        {"code": "A2", "name": "Elementary", "description": "Everyday expressions and simple sentences"},
        {"code": "B1", "name": "Intermediate", "description": "Main points of clear standard input"},
        {"code": "B2", "name": "Upper Intermediate", "description": "Complex texts and spontaneous interaction"},
        {"code": "C1", "name": "Advanced", "description": "Wide range of demanding texts"},
        {"code": "C2", "name": "Proficiency", "description": "Near-native fluency"}
    ]
    return {"levels": levels}