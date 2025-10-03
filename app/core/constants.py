from enum import Enum

# User Roles
class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"
    MODERATOR = "moderator"

# Language Levels (CEFR)
class LanguageLevel(str, Enum):
    A1 = "A1"  # Beginner
    A2 = "A2"  # Elementary
    B1 = "B1"  # Intermediate
    B2 = "B2"  # Upper Intermediate
    C1 = "C1"  # Advanced
    C2 = "C2"  # Proficiency

# Available Languages
class Language(str, Enum):
    igbo = "igbo"
    yoruba = "yoruba"
    housa = "housa"

# Exercise Types
class ExerciseType(str, Enum):
    TRANSLATE = "translate"
    FILL_BLANK = "fill_blank"
    MULTIPLE_CHOICE = "multiple_choice"
    LISTENING = "listening"
    SPEAKING = "speaking"
    MATCH_PAIRS = "match_pairs"

# XP Values
XP_VALUES = {
    "lesson_complete": 10,
    "exercise_correct": 5,
    "streak_bonus": 5,
    "perfect_lesson": 15,
    "daily_goal": 20
}

# Streak Settings
STREAK_FREEZE_COST = 10  # Lingots
MAX_STREAK_FREEZES = 2

# Daily Goals (XP)
DAILY_GOALS = {
    "casual": 10,
    "regular": 20,
    "serious": 50,
    "intense": 100
}

# Lesson Settings
MIN_EXERCISES_PER_LESSON = 5
MAX_EXERCISES_PER_LESSON = 20
PASSING_SCORE_PERCENTAGE = 80

# Leaderboard
LEADERBOARD_TOP_COUNT = 50
LEADERBOARD_REFRESH_MINUTES = 60