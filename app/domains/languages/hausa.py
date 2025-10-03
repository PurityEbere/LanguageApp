"""
Hausa Language Module
Business rules, translations, grammar, and cultural content for Hausa
"""
from typing import Dict, List, Tuple
from enum import Enum


class HausaDialect(str, Enum):
    STANDARD = "standard"  # Standard Nigerian Hausa
    KANO = "kano"
    SOKOTO = "sokoto"
    ZARIA = "zaria"


class HausaLanguage:
    """Core Hausa language logic and content"""
    
    LANGUAGE_CODE = "ha"
    LANGUAGE_NAME = "Hausa"
    FLAG_EMOJI = "🇳🇬"
    
    @staticmethod
    def get_lesson_data(lesson_id: str = "lesson_1") -> Dict:
        """
        Get lesson data in frontend-compatible format
        Matches the structure from lessonData
        """
        return {
            "lessonId": lesson_id,
            "title": "Gaisuwa (Greetings)",
            "bubbles": [
                {
                    "id": "bubble_1",
                    "title": "Introduction to Hausa Greetings",
                    "steps": [
                        {
                            "id": "step_1",
                            "type": "listen",
                            "question": "Tap what you hear:",
                            "options": [
                                {"text": "Sannu", "correct": False},
                                {"text": "Ina kwana", "correct": True},
                                {"text": "Lafiya lau", "correct": False},
                            ],
                            "answer": "Ina kwana",
                            "audioText": "Ina kwana",
                            "audioUrl": "https://actions.google.com/sounds/v1/alarms/beep_short.ogg",
                        },
                        {
                            "id": "step_2",
                            "type": "match",
                            "question": "Tap on the matching pair",
                            "pairs": [
                                {
                                    "id": "h1",
                                    "pairId": "morning",
                                    "label": "Ina kwana",
                                    "language": "hausa",
                                },
                                {
                                    "id": "e1",
                                    "pairId": "morning",
                                    "label": "Good morning",
                                    "language": "english",
                                },
                                {
                                    "id": "h2",
                                    "pairId": "hello",
                                    "label": "Sannu",
                                    "language": "hausa",
                                },
                                {
                                    "id": "e2",
                                    "pairId": "hello",
                                    "label": "Hello",
                                    "language": "english",
                                },
                                {
                                    "id": "h3",
                                    "pairId": "fine",
                                    "label": "Lafiya lau",
                                    "language": "hausa",
                                },
                                {
                                    "id": "e3",
                                    "pairId": "fine",
                                    "label": "I'm fine",
                                    "language": "english",
                                },
                                {
                                    "id": "h4",
                                    "pairId": "how",
                                    "label": "Yaya kake",
                                    "language": "hausa",
                                },
                                {
                                    "id": "e4",
                                    "pairId": "how",
                                    "label": "How are you",
                                    "language": "english",
                                },
                                {
                                    "id": "h5",
                                    "pairId": "thanks",
                                    "label": "Na gode",
                                    "language": "hausa",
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
                                {"id": "1112wsd", "label": "Ina kwana (Good morning)", "isCorrect": False},
                                {"id": "2221sxc", "label": "Na gode (Thank you)", "isCorrect": False},
                                {"id": "3334dcf", "label": "Sannu da zuwa (Welcome)", "isCorrect": True},
                            ],
                        },
                        {
                            "id": "step_4",
                            "type": "drag-drop1",
                            "title": "Complete the Chat",
                            "question": "Lafiya lau. Na gode",
                            "data": [
                                {"id": "efgus", "text": "gode", "isUsed": False},
                                {"id": "dbjsu", "text": "La", "isUsed": False},
                                {"id": "fndlj", "text": "lau", "isUsed": False},
                                {"id": "sjowd", "text": "fi", "isUsed": False},
                                {"id": "aslui", "text": "ya", "isUsed": False},
                                {"id": "qwpos", "text": "Na", "isUsed": False},
                            ],
                            "answer": ["La", "fi", "ya", "lau"],
                        },
                        {
                            "id": "step_5",
                            "type": "drag-drop2",
                            "title": "Complete the sentence with the right word",
                            "question": "Na jin daɗin",
                            "data": [
                                {"id": "vfffd", "text": "lafiya", "isUsed": False},
                                {"id": "chjsd", "text": "ganinke", "isUsed": False},
                                {"id": "hjdsd", "text": "ganinka", "isUsed": False},
                                {"id": "ashuw", "text": "ganinki", "isUsed": False},
                            ],
                            "answer": ["ganinka"],
                        },
                        {
                            "id": "step_6",
                            "type": "drag-drop3",
                            "title": "Translate this sentence",
                            "audioText": "Sannu da zuwa, Hajiya Aisha!",
                            "data": [
                                {"id": "vfffxxaad", "text": "Sannu", "isUsed": False},
                                {"id": "chjaxasd", "text": "da", "isUsed": False},
                                {"id": "hjdsasad", "text": "zuwa", "isUsed": False},
                                {"id": "ashusaaw", "text": "Hajiya", "isUsed": False},
                                {"id": "dsjkwsas", "text": "Aisha", "isUsed": False},
                            ],
                            "answer": ["Sannu", "da", "zuwa"],
                        },
                    ],
                }
            ],
        }
    
    @staticmethod
    def get_vocabulary_pairs() -> List[Dict]:
        """Get vocabulary pairs for matching exercises"""
        return [
            {"hausa": "Ina kwana", "english": "Good morning", "category": "greetings"},
            {"hausa": "Ina wuni", "english": "Good afternoon", "category": "greetings"},
            {"hausa": "Ina maraice", "english": "Good evening", "category": "greetings"},
            {"hausa": "Sannu", "english": "Hello", "category": "greetings"},
            {"hausa": "Yaya kake", "english": "How are you? (male)", "category": "greetings"},
            {"hausa": "Lafiya lau", "english": "I'm fine", "category": "responses"},
            {"hausa": "Na gode", "english": "Thank you", "category": "courtesy"},
            {"hausa": "Don Allah", "english": "Please", "category": "courtesy"},
            {"hausa": "Sannu da zuwa", "english": "Welcome", "category": "greetings"},
            {"hausa": "Sunana...", "english": "My name is...", "category": "introduction"},
        ]
    
    @staticmethod
    def get_basic_phrases() -> List[Dict]:"""
Hausa Language Module
Business rules, translations, grammar, and cultural content for Hausa
"""
from typing import Dict, List, Tuple
from enum import Enum


class HausaDialect(str, Enum):
    STANDARD = "standard"  # Standard Nigerian Hausa
    KANO = "kano"
    SOKOTO = "sokoto"
    ZARIA = "zaria"


class HausaLanguage:
    """Core Hausa language logic and content"""
    
    LANGUAGE_CODE = "ha"
    LANGUAGE_NAME = "Hausa"
    FLAG_EMOJI = "🇳🇬"
    
    # Special Hausa characters
    SPECIAL_CHARS = ["ɓ", "ɗ", "ƙ", "ts", "sh"]
    
    # Vowels (including long vowels)
    VOWELS = ["a", "e", "i", "o", "u"]
    LONG_VOWELS = ["aa", "ee", "ii", "oo", "uu"]
    
    @staticmethod
    def get_basic_phrases() -> List[Dict]:
        """Essential Hausa phrases for beginners"""
        return [
            {
                "hausa": "Sannu",
                "english": "Hello/Greetings",
                "pronunciation": "sahn-noo",
                "response": "Yauwa/Sannu kadai",
                "context": "Universal informal greeting",
                "gender_neutral": True
            },
            {
                "hausa": "Ina kwana?",
                "english": "Good morning (How did you sleep?)",
                "pronunciation": "ee-nah kwah-nah",
                "response": "Lahiya lau (Fine, only goodness)",
                "context": "Morning greeting",
                "literal": "How did you pass the night?"
            },
            {
                "hausa": "Ina wuni?",
                "english": "Good afternoon",
                "pronunciation": "ee-nah woo-nee",
                "response": "Lahiya lau",
                "context": "Afternoon greeting",
                "literal": "How is the afternoon?"
            },
            {
                "hausa": "Ina yini?",
                "english": "Good day",
                "pronunciation": "ee-nah yee-nee",
                "response": "Lahiya lau",
                "context": "Daytime greeting",
                "literal": "How is the day?"
            },
            {
                "hausa": "Ina maraice?",
                "english": "Good evening",
                "pronunciation": "ee-nah mah-rah-ee-cheh",
                "response": "Lahiya lau",
                "context": "Evening greeting",
                "literal": "How is the evening?"
            },
            {
                "hausa": "Yaya kake/kike?",
                "english": "How are you? (male/female)",
                "pronunciation": "yah-yah kah-keh/kee-keh",
                "response": "Lahiya lau",
                "context": "Casual inquiry about wellbeing",
                "gender_specific": True
            },
            {
                "hausa": "Na gode",
                "english": "Thank you",
                "pronunciation": "nah goh-deh",
                "response": "Ba komi/Ko kadan",
                "context": "Expressing gratitude",
                "literal": "I thank you"
            },
            {
                "hausa": "Don Allah",
                "english": "Please",
                "pronunciation": "don ahl-lah",
                "context": "Making polite requests",
                "literal": "For Allah's sake"
            },
            {
                "hausa": "Sunana...",
                "english": "My name is...",
                "pronunciation": "soo-nah-nah",
                "context": "Introduction",
                "literal": "My name..."
            },
            {
                "hausa": "Mene ne sunanka?",
                "english": "What is your name? (male)",
                "pronunciation": "meh-neh neh soo-nahn-kah",
                "context": "Asking name (male addressee)"
            },
            {
                "hausa": "Mene ne sunanki?",
                "english": "What is your name? (female)",
                "pronunciation": "meh-neh neh soo-nahn-kee",
                "context": "Asking name (female addressee)",
                "gender_specific": True
            },
            {
                "hausa": "Sai anjima",
                "english": "Goodbye (see you later)",
                "pronunciation": "sai ahn-jee-mah",
                "response": "Sai anjima",
                "context": "Parting phrase"
            }
        ]
    
    @staticmethod
    def get_family_vocabulary() -> List[Dict]:
        """Hausa family member terms"""
        return [
            {"hausa": "uba", "english": "father", "pronunciation": "oo-bah"},
            {"hausa": "uwa", "english": "mother", "pronunciation": "oo-wah"},
            {"hausa": "ɗa", "english": "son/child", "pronunciation": "da (implosive d)"},
            {"hausa": "'ya", "english": "daughter", "pronunciation": "yah"},
            {"hausa": "ɗan'uwa", "english": "brother", "pronunciation": "dan-oo-wah"},
            {"hausa": "'yar'uwa", "english": "sister", "pronunciation": "yar-oo-wah"},
            {"hausa": "kaka", "english": "grandmother/grandfather", "pronunciation": "kah-kah"},
            {"hausa": "jika", "english": "grandchild", "pronunciation": "jee-kah"},
            {"hausa": "miji", "english": "husband", "pronunciation": "mee-jee"},
            {"hausa": "mata", "english": "wife", "pronunciation": "mah-tah"},
            {"hausa": "babba", "english": "older sibling/elder", "pronunciation": "bah-bah"},
            {"hausa": "ƙane", "english": "younger sibling", "pronunciation": "kah-neh"}
        ]
    
    @staticmethod
    def get_numbers() -> Dict[int, Dict]:
        """Hausa counting system (decimal system)"""
        return {
            0: {"hausa": "sifili", "pronunciation": "see-fee-lee"},
            1: {"hausa": "ɗaya", "pronunciation": "dah-yah"},
            2: {"hausa": "biyu", "pronunciation": "bee-yoo"},
            3: {"hausa": "uku", "pronunciation": "oo-koo"},
            4: {"hausa": "huɗu", "pronunciation": "hoo-doo"},
            5: {"hausa": "biyar", "pronunciation": "bee-yahr"},
            6: {"hausa": "shida", "pronunciation": "shee-dah"},
            7: {"hausa": "bakwai", "pronunciation": "bahk-wai"},
            8: {"hausa": "takwas", "pronunciation": "tahk-wahs"},
            9: {"hausa": "tara", "pronunciation": "tah-rah"},
            10: {"hausa": "goma", "pronunciation": "goh-mah"},
            20: {"hausa": "ashirin", "pronunciation": "ah-shee-reen"},
            30: {"hausa": "talatin", "pronunciation": "tah-lah-teen"},
            40: {"hausa": "arba'in", "pronunciation": "ahr-bah-een"},
            50: {"hausa": "hamsin", "pronunciation": "hahm-seen"},
            100: {"hausa": "ɗari", "pronunciation": "dah-ree"},
            1000: {"hausa": "dubu", "pronunciation": "doo-boo"}
        }
    
    @staticmethod
    def get_days_of_week() -> List[Dict]:
        """Days of the week in Hausa"""
        return [
            {"hausa": "Lahadi", "english": "Sunday", "pronunciation": "lah-hah-dee"},
            {"hausa": "Litinin", "english": "Monday", "pronunciation": "lee-tee-neen"},
            {"hausa": "Talata", "english": "Tuesday", "pronunciation": "tah-lah-tah"},
            {"hausa": "Laraba", "english": "Wednesday", "pronunciation": "lah-rah-bah"},
            {"hausa": "Alhamis", "english": "Thursday", "pronunciation": "ahl-hah-mees"},
            {"hausa": "Jumma'a", "english": "Friday", "pronunciation": "joom-mah-ah"},
            {"hausa": "Asabar", "english": "Saturday", "pronunciation": "ah-sah-bahr"}
        ]
    
    @staticmethod
    def get_colors() -> List[Dict]:
        """Common colors in Hausa"""
        return [
            {"hausa": "fari", "english": "white", "pronunciation": "fah-ree"},
            {"hausa": "baki", "english": "black", "pronunciation": "bah-kee"},
            {"hausa": "ja", "english": "red", "pronunciation": "jah"},
            {"hausa": "kore", "english": "green", "pronunciation": "koh-reh"},
            {"hausa": "shuɗi", "english": "blue", "pronunciation": "shoo-dee"},
            {"hausa": "rawaya", "english": "yellow", "pronunciation": "rah-wah-yah"},
            {"hausa": "ruwan kasa", "english": "brown", "pronunciation": "roo-wahn kah-sah", "literal": "color of soil"}
        ]
    
    @staticmethod
    def get_grammar_rules() -> Dict[str, str]:
        """Key Hausa grammar rules"""
        return {
            "tone": "Hausa uses high and low tones, but tone is less crucial than in Yoruba. However, vowel length is very important.",
            "vowel_length": "Long vowels (aa, ee, ii, oo, uu) vs short vowels change meaning: 'baki' (black) vs 'baakii' (mouth)",
            "gender": "Hausa has grammatical gender. Nouns are masculine or feminine, affecting pronouns and verb forms.",
            "word_order": "Basic order is Subject-Verb-Object (SVO). Questions often use 'wa/me' (who/what) at the beginning.",
            "pronouns": "Pronouns change based on gender: ka/ki (you masculine/feminine), shi/ita (he/she)",
            "plurals": "Various plural formations: add suffixes like -ai, -aye, -una, or use different words",
            "aspect": "Hausa emphasizes aspect (completed/ongoing) over tense. Uses particles like 'na/ta' (continuous), 'ya/ta' (perfective)",
            "arabic_influence": "Many words borrowed from Arabic, especially religious and abstract terms"
        }
    
    @staticmethod
    def get_cultural_notes() -> List[Dict]:
        """Important cultural context for Hausa language learners"""
        return [
            {
                "topic": "Islamic Influence",
                "note": "Hausa culture is heavily influenced by Islam. Greetings often include 'Assalamu alaikum' (Peace be upon you) with response 'Wa alaikum salam'."
            },
            {
                "topic": "Gender Considerations",
                "note": "Be mindful of gender-specific pronouns and terms. Always use the appropriate form when addressing someone."
            },
            {
                "topic": "Respect Language",
                "note": "Use 'ku' (you plural) when addressing elders or showing respect, even for one person. Similar to French 'vous'."
            },
            {
                "topic": "Naming Ceremony (Suna)",
                "note": "Names are given on the 7th day after birth in a ceremony called 'Suna'. Names often have Arabic or Islamic significance."
            },
            {
                "topic": "Bargaining Culture",
                "note": "Bargaining in markets is expected and part of social interaction. Learning numbers and negotiation phrases is essential."
            },
            {
                "topic": "Hospitality",
                "note": "Hausa people are known for their hospitality. Refusing food or drink can be seen as rude. Say 'Na ƙoshi' (I'm full) politely."
            }
        ]
    
    @staticmethod
    def validate_pronunciation(user_input: str, expected: str) -> Tuple[bool, float]:
        """
        Validate user pronunciation attempt
        Returns (is_correct, similarity_score)
        """
        user_cleaned = user_input.lower().strip()
        expected_cleaned = expected.lower().strip()
        
        if user_cleaned == expected_cleaned:
            return True, 100.0
        
        matches = sum(1 for a, b in zip(user_cleaned, expected_cleaned) if a == b)
        max_len = max(len(user_cleaned), len(expected_cleaned))
        similarity = (matches / max_len) * 100 if max_len > 0 else 0
        
        is_correct = similarity >= 80
        return is_correct, similarity
    
    @staticmethod
    def get_common_mistakes() -> List[Dict]:
        """Common mistakes English speakers make when learning Hausa"""
        return [
            {
                "mistake": "Confusing vowel length",
                "explanation": "Short vs long vowels change meanings completely: 'maza' (men) vs 'maazaa' (sorcerer)",
                "tip": "Practice holding long vowels twice as long as short ones"
            },
            {
                "mistake": "Wrong gender pronouns",
                "explanation": "Using masculine forms with females or vice versa: 'ka' (you-masc) vs 'ki' (you-fem)",
                "tip": "Always confirm the person's gender before choosing pronoun form"
            },
            {
                "mistake": "Mispronouncing ɓ and ɗ",
                "explanation": "These are implosive consonants, pronounced by pulling air in, not pushing out",
                "tip": "Practice with minimal pairs and listen carefully to native speakers"
            },
            {
                "mistake": "Direct translation from English",
                "explanation": "Hausa structure differs from English, especially in questions and verb aspects",
                "tip": "Learn phrases as units rather than word-by-word translation"
            }
        ]
    
    @staticmethod
    def get_learning_path() -> List[Dict]:
        """Recommended learning progression for Hausa"""
        return [
            {
                "level": "Beginner",
                "units": [
                    "Basic Greetings and Responses",
                    "Numbers and Counting",
                    "Family Members",
                    "Common Objects and Foods",
                    "Basic Pronouns and Gender"
                ],
                "xp_required": 0
            },
            {
                "level": "Elementary",
                "units": [
                    "Days, Months, and Time",
                    "Colors and Descriptions",
                    "Market and Shopping Vocabulary",
                    "Present Continuous Tense",
                    "Simple Questions and Answers"
                ],
                "xp_required": 500
            },
            {
                "level": "Intermediate",
                "units": [
                    "Perfective and Imperfective Aspects",
                    "Travel and Directions",
                    "Health and Body Parts",
                    "Weather and Nature",
                    "Cultural Practices"
                ],
                "xp_required": 1500
            },
            {
                "level": "Advanced",
                "units": [
                    "Complex Grammar Structures",
                    "Proverbs (Karin Magana)",
                    "Business Hausa",
                    "Literature and Poetry",
                    "Regional Dialects"
                ],
                "xp_required": 3000
            }
        ]
    
    @staticmethod
    def get_food_vocabulary() -> List[Dict]:
        """Common Hausa foods and dishes"""
        return [
            {"hausa": "tuwo", "english": "pounded yam/rice cake", "pronunciation": "too-woh"},
            {"hausa": "miya", "english": "soup/stew", "pronunciation": "mee-yah"},
            {"hausa": "fura", "english": "millet balls drink", "pronunciation": "foo-rah"},
            {"hausa": "kosai", "english": "bean cakes", "pronunciation": "koh-sai"},
            {"hausa": "dankali", "english": "sweet potato", "pronunciation": "dahn-kah-lee"},
            {"hausa": "wake", "english": "beans", "pronunciation": "wah-keh"},
            {"hausa": "nama", "english": "meat", "pronunciation": "nah-mah"},
            {"hausa": "kifi", "english": "fish", "pronunciation": "kee-fee"}
        ]