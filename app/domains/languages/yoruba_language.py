"""
Yoruba Language Module
Business rules, translations, grammar, and cultural content for Yoruba
"""
from typing import Dict, List, Tuple
from enum import Enum


class YorubaDialect(str, Enum):
    STANDARD = "standard"  # Standard Yoruba
    OYO = "oyo"
    EGBA = "egba"
    IJEBU = "ijebu"


class YorubaLanguage:
    """Core Yoruba language logic and content"""
    
    LANGUAGE_CODE = "yo"
    LANGUAGE_NAME = "Yoruba"
    FLAG_EMOJI = "🇳🇬"
    
    # Vowels with tonal marks
    VOWELS = ["a", "e", "ẹ", "i", "o", "ọ", "u"]
    
    # Consonants
    CONSONANTS = ["b", "d", "f", "g", "gb", "h", "j", "k", "l", "m", "n", "p", "r", "s", "ṣ", "t", "w", "y"]
    
    @staticmethod
    def get_lesson_data(lesson_id: str = "lesson_1") -> Dict:
        """
        Get lesson data in frontend-compatible format
        Matches the structure from lessonData
        """
        return {
            "lessonId": lesson_id,
            "title": "Ìkíni (Greetings)",
            "bubbles": [
                {
                    "id": "bubble_1",
                    "title": "Introduction to Yoruba Greetings",
                    "steps": [
                        {
                            "id": "step_1",
                            "type": "listen",
                            "question": "Tap what you hear:",
                            "options": [
                                {"text": "Ẹ kú àárọ̀", "correct": True},
                                {"text": "Ẹ kú alẹ́", "correct": False},
                                {"text": "Báwo ni", "correct": False},
                            ],
                            "answer": "Ẹ kú àárọ̀",
                            "audioText": "Ẹ kú àárọ̀",
                            "audioUrl": "https://actions.google.com/sounds/v1/alarms/beep_short.ogg",
                        },
                        {
                            "id": "step_2",
                            "type": "match",
                            "question": "Tap on the matching pair",
                            "pairs": [
                                {
                                    "id": "y1",
                                    "pairId": "morning",
                                    "label": "Ẹ kú àárọ̀",
                                    "language": "yoruba",
                                },
                                {
                                    "id": "e1",
                                    "pairId": "morning",
                                    "label": "Good morning",
                                    "language": "english",
                                },
                                {
                                    "id": "y2",
                                    "pairId": "afternoon",
                                    "label": "Ẹ kú ọ̀sán",
                                    "language": "yoruba",
                                },
                                {
                                    "id": "e2",
                                    "pairId": "afternoon",
                                    "label": "Good afternoon",
                                    "language": "english",
                                },
                                {
                                    "id": "y3",
                                    "pairId": "evening",
                                    "label": "Ẹ kú alẹ́",
                                    "language": "yoruba",
                                },
                                {
                                    "id": "e3",
                                    "pairId": "evening",
                                    "label": "Good evening",
                                    "language": "english",
                                },
                                {
                                    "id": "y4",
                                    "pairId": "howareyou",
                                    "label": "Báwo ni?",
                                    "language": "yoruba",
                                },
                                {
                                    "id": "e4",
                                    "pairId": "howareyou",
                                    "label": "How are you?",
                                    "language": "english",
                                },
                                {
                                    "id": "y5",
                                    "pairId": "thanks",
                                    "label": "Ẹ ṣé",
                                    "language": "yoruba",
                                },
                                {
                                    "id": "e5",
                                    "pairId": "thanks",
                                    "label": "Thank you",
                                    "language": "english",
                                },
                            ],
                        },
                        {
                            "id": "step_3",
                            "type": "chat",
                            "question": "A guest walks into your home. What should you say?",
                            "options": [
                                {"id": "1112yow", "label": "Ẹ kú àárọ̀ (Good morning)", "isCorrect": False},
                                {"id": "2221yox", "label": "Ẹ ṣé (Thank you)", "isCorrect": False},
                                {"id": "3334yoz", "label": "Ẹ káàbọ̀ (Welcome)", "isCorrect": True},
                            ],
                        },
                        {
                            "id": "step_4",
                            "type": "drag-drop1",
                            "title": "Complete the Chat",
                            "question": "Mo wà dáadáa. Ẹ ṣé",
                            "data": [
                                {"id": "yo1", "text": "Mo", "isUsed": False},
                                {"id": "yo2", "text": "wà", "isUsed": False},
                                {"id": "yo3", "text": "dá", "isUsed": False},
                                {"id": "yo4", "text": "a", "isUsed": False},
                                {"id": "yo5", "text": "dáa", "isUsed": False},
                                {"id": "yo6", "text": "ṣé", "isUsed": False},
                            ],
                            "answer": ["Mo", "wà", "dá", "a", "dáa"],
                        },
                        {
                            "id": "step_5",
                            "type": "drag-drop2",
                            "title": "Complete the sentence with the right word",
                            "question": "Orúkọ mi ni",
                            "data": [
                                {"id": "yon1", "text": "Adébáyọ̀", "isUsed": False},
                                {"id": "yon2", "text": "Olúwatóyìn", "isUsed": False},
                                {"id": "yon3", "text": "Chúkwúdí", "isUsed": False},
                                {"id": "yon4", "text": "Ngọ́zị", "isUsed": False},
                            ],
                            "answer": ["Adébáyọ̀"],
                        },
                        {
                            "id": "step_6",
                            "type": "drag-drop3",
                            "title": "Translate this sentence",
                            "audioText": "Ẹ káàbọ̀, Ọmọ Káyọ̀dé!",
                            "data": [
                                {"id": "yot1", "text": "Ẹ", "isUsed": False},
                                {"id": "yot2", "text": "káàbọ̀", "isUsed": False},
                                {"id": "yot3", "text": "Ọmọ", "isUsed": False},
                                {"id": "yot4", "text": "Káyọ̀dé", "isUsed": False},
                            ],
                            "answer": ["Ẹ", "káàbọ̀"],
                        },
                    ],
                }
            ],
        }
    
    @staticmethod
    def get_vocabulary_pairs() -> List[Dict]:
        """Get vocabulary pairs for matching exercises"""
        return [
            {"yoruba": "Ẹ kú àárọ̀", "english": "Good morning", "category": "greetings"},
            {"yoruba": "Ẹ kú ọ̀sán", "english": "Good afternoon", "category": "greetings"},
            {"yoruba": "Ẹ kú alẹ́", "english": "Good evening", "category": "greetings"},
            {"yoruba": "Báwo ni?", "english": "How are you?", "category": "greetings"},
            {"yoruba": "Mo wà dáadáa", "english": "I am fine", "category": "responses"},
            {"yoruba": "Ẹ ṣé", "english": "Thank you", "category": "courtesy"},
            {"yoruba": "Jọ̀wọ́", "english": "Please", "category": "courtesy"},
            {"yoruba": "Ẹ káàbọ̀", "english": "Welcome", "category": "greetings"},
            {"yoruba": "Orúkọ mi ni...", "english": "My name is...", "category": "introduction"},
            {"yoruba": "Kí ni orúkọ rẹ?", "english": "What is your name?", "category": "questions"},
        ]
    
    @staticmethod
    def get_basic_phrases() -> List[Dict]:
        """Essential Yoruba phrases for beginners"""
        return [
            {
                "yoruba": "Ẹ kú àárọ̀",
                "english": "Good morning",
                "pronunciation": "eh-koo-ah-roh",
                "literal": "Greetings for surviving the morning",
                "response": "Ẹ kú àárọ̀ o",
                "context": "Used from dawn to around 11am",
                "audioUrl": None,
            },
            {
                "yoruba": "Ẹ kú ọ̀sán",
                "english": "Good afternoon",
                "pronunciation": "eh-koo-oh-san",
                "literal": "Greetings for the afternoon",
                "response": "Ẹ kú ọ̀sán o",
                "context": "Used from 11am to around 4pm",
                "audioUrl": None,
            },
            {
                "yoruba": "Ẹ kú alẹ́",
                "english": "Good evening",
                "pronunciation": "eh-koo-ah-leh",
                "literal": "Greetings for surviving the evening",
                "response": "Ẹ kú alẹ́ o",
                "context": "Used from 4pm to bedtime",
                "audioUrl": None,
            },
            {
                "yoruba": "Báwo ni?",
                "english": "How are you?",
                "pronunciation": "bah-wo-nee",
                "literal": "How is it?",
                "response": "Mo wà dáadáa",
                "context": "Casual greeting",
                "audioUrl": None,
            },
            {
                "yoruba": "Mo wà dáadáa",
                "english": "I am fine",
                "pronunciation": "moh-wah-dah-dah",
                "literal": "I am well/good",
                "response": "Ó dára",
                "context": "Response to 'How are you?'",
                "audioUrl": None,
            },
        ]
    
    @staticmethod
    def get_family_vocabulary() -> List[Dict]:
        """Yoruba family member terms"""
        return [
            {"yoruba": "bàbá", "english": "father", "pronunciation": "bah-bah"},
            {"yoruba": "màmá / ìyá", "english": "mother", "pronunciation": "mah-mah / ee-yah"},
            {"yoruba": "ọmọ", "english": "child", "pronunciation": "oh-moh"},
            {"yoruba": "ọmọkùnrin", "english": "son/boy", "pronunciation": "oh-moh-koon-reen"},
            {"yoruba": "ọmọbìnrin", "english": "daughter/girl", "pronunciation": "oh-moh-been-reen"},
            {"yoruba": "ẹ̀gbọ́n", "english": "older sibling", "pronunciation": "eh-gbon"},
            {"yoruba": "àbúrò", "english": "younger sibling", "pronunciation": "ah-boo-roh"},
        ]
    
    @staticmethod
    def get_numbers() -> Dict[int, Dict]:
        """Yoruba counting system (base-20 vigesimal system)"""
        return {
            1: {"yoruba": "ọ̀kan", "pronunciation": "oh-kan"},
            2: {"yoruba": "méjì", "pronunciation": "meh-jee"},
            3: {"yoruba": "mẹ́ta", "pronunciation": "meh-tah"},
            4: {"yoruba": "mẹ́rin", "pronunciation": "meh-reen"},
            5: {"yoruba": "márùn-ún", "pronunciation": "mah-roon-oon"},
            6: {"yoruba": "mẹ́fà", "pronunciation": "meh-fah"},
            7: {"yoruba": "méje", "pronunciation": "meh-jeh"},
            8: {"yoruba": "mẹ́jọ", "pronunciation": "meh-joh"},
            9: {"yoruba": "mẹ́sàn-án", "pronunciation": "meh-san-an"},
            10: {"yoruba": "mẹ́wàá", "pronunciation": "meh-wah"},
        }