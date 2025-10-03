"""
Igbo Language Module
Business rules, translations, grammar, and cultural content for Igbo
"""
from typing import Dict, List, Tuple
from enum import Enum


class IgboDialect(str, Enum):
    STANDARD = "standard"  # Central Igbo
    OWERRI = "owerri"
    ONITSHA = "onitsha"
    NNEWI = "nnewi"


class IgboLanguage:
    """Core Igbo language logic and content"""
    
    LANGUAGE_CODE = "ig"
    LANGUAGE_NAME = "Igbo"
    FLAG_EMOJI = "🇳🇬"
    
    @staticmethod
    def get_lesson_data(lesson_id: str = "lesson_1") -> Dict:
        """
        Get lesson data in frontend-compatible format
        Matches the structure from lessonData
        """
        return {
            "lessonId": lesson_id,
            "title": "Ekele (Greetings)",
            "bubbles": [
                {
                    "id": "bubble_1",
                    "title": "Introduction to Igbo Greetings",
                    "steps": [
                        {
                            "id": "step_1",
                            "type": "listen",
                            "question": "Tap what you hear:",
                            "options": [
                                {"text": "Nnọọ", "correct": True},
                                {"text": "Daalụ", "correct": False},
                                {"text": "Ka ọ dị", "correct": False},
                            ],
                            "answer": "Nnọọ",
                            "audioText": "Nnọọ",
                            "audioUrl": "https://actions.google.com/sounds/v1/alarms/beep_short.ogg",
                        },
                        {
                            "id": "step_2",
                            "type": "match",
                            "question": "Tap on the matching pair",
                            "pairs": [
                                {
                                    "id": "i1",
                                    "pairId": "hello",
                                    "label": "Nnọọ",
                                    "language": "igbo",
                                },
                                {
                                    "id": "e1",
                                    "pairId": "hello",
                                    "label": "Hello",
                                    "language": "english",
                                },
                                {
                                    "id": "i2",
                                    "pairId": "morning",
                                    "label": "Ụtụtụ ọma",
                                    "language": "igbo",
                                },
                                {
                                    "id": "e2",
                                    "pairId": "morning",
                                    "label": "Good morning",
                                    "language": "english",
                                },
                                {
                                    "id": "i3",
                                    "pairId": "howareyou",
                                    "label": "Ka ọ dị?",
                                    "language": "igbo",
                                },
                                {
                                    "id": "e3",
                                    "pairId": "howareyou",
                                    "label": "How are you?",
                                    "language": "english",
                                },
                                {
                                    "id": "i4",
                                    "pairId": "fine",
                                    "label": "Ọ dị mma",
                                    "language": "igbo",
                                },
                                {
                                    "id": "e4",
                                    "pairId": "fine",
                                    "label": "I'm fine",
                                    "language": "english",
                                },
                                {
                                    "id": "i5",
                                    "pairId": "thanks",
                                    "label": "Daalụ",
                                    "language": "igbo",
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
                                {"id": "1112igb", "label": "Ụtụtụ ọma (Good morning)", "isCorrect": False},
                                {"id": "2221igc", "label": "Daalụ (Thank you)", "isCorrect": False},
                                {"id": "3334igd", "label": "Nnọọ / Ị bịala (Welcome)", "isCorrect": True},
                            ],
                        },
                        {
                            "id": "step_4",
                            "type": "drag-drop1",
                            "title": "Complete the Chat",
                            "question": "Ọ dị mma. Daalụ",
                            "data": [
                                {"id": "ig1", "text": "Ọ", "isUsed": False},
                                {"id": "ig2", "text": "dị", "isUsed": False},
                                {"id": "ig3", "text": "mma", "isUsed": False},
                                {"id": "ig4", "text": "Daa", "isUsed": False},
                                {"id": "ig5", "text": "lụ", "isUsed": False},
                            ],
                            "answer": ["Ọ", "dị", "mma"],
                        },
                        {
                            "id": "step_5",
                            "type": "drag-drop2",
                            "title": "Complete the sentence with the right word",
                            "question": "Aha m bụ",
                            "data": [
                                {"id": "ign1", "text": "Chinedu", "isUsed": False},
                                {"id": "ign2", "text": "Ngozi", "isUsed": False},
                                {"id": "ign3", "text": "Adebayo", "isUsed": False},
                                {"id": "ign4", "text": "Aminat", "isUsed": False},
                            ],
                            "answer": ["Chinedu"],
                        },
                        {
                            "id": "step_6",
                            "type": "drag-drop3",
                            "title": "Translate this sentence",
                            "audioText": "Nnọọ, Ị bịala nọọ!",
                            "data": [
                                {"id": "igt1", "text": "Nnọọ", "isUsed": False},
                                {"id": "igt2", "text": "Ị", "isUsed": False},
                                {"id": "igt3", "text": "bịala", "isUsed": False},
                                {"id": "igt4", "text": "nọọ", "isUsed": False},
                            ],
                            "answer": ["Nnọọ"],
                        },
                    ],
                }
            ],
        }
    
    @staticmethod
    def get_vocabulary_pairs() -> List[Dict]:
        """Get vocabulary pairs for matching exercises"""
        return [
            {"igbo": "Nnọọ", "english": "Hello", "category": "greetings"},
            {"igbo": "Ụtụtụ ọma", "english": "Good morning", "category": "greetings"},
            {"igbo": "Ehihie ọma", "english": "Good afternoon", "category": "greetings"},
            {"igbo": "Ka ọ dị?", "english": "How are you?", "category": "greetings"},
            {"igbo": "Ọ dị mma", "english": "I'm fine", "category": "responses"},
            {"igbo": "Daalụ", "english": "Thank you", "category": "courtesy"},
            {"igbo": "Biko", "english": "Please", "category": "courtesy"},
            {"igbo": "Ị bịala", "english": "Welcome", "category": "greetings"},
            {"igbo": "Aha m bụ...", "english": "My name is...", "category": "introduction"},
        ]
    
    @staticmethod
    def get_basic_phrases() -> List[Dict]:
        """Essential Igbo phrases for beginners"""
        return [
            {
                "igbo": "Nnọọ",
                "english": "Hello/Welcome",
                "pronunciation": "n-naw-aw",
                "response": "Nnọọ",
                "context": "Universal greeting",
                "audioUrl": None,
            },
            {
                "igbo": "Ụtụtụ ọma",
                "english": "Good morning",
                "pronunciation": "oo-too-too oh-mah",
                "response": "Ụtụtụ ọma",
                "context": "Morning greeting",
                "audioUrl": None,
            },
            {
                "igbo": "Ka ọ dị?",
                "english": "How are you?",
                "pronunciation": "kah oh dee",
                "response": "Ọ dị mma",
                "context": "Asking about wellbeing",
                "audioUrl": None,
            },
            {
                "igbo": "Ọ dị mma",
                "english": "I am fine",
                "pronunciation": "oh dee m-mah",
                "context": "Response to greetings",
                "audioUrl": None,
            },
            {
                "igbo": "Daalụ",
                "english": "Thank you",
                "pronunciation": "dah-ah-loo",
                "response": "Ọ dị mma",
                "context": "Expressing gratitude",
                "audioUrl": None,
            },
        ]
    
    @staticmethod
    def get_family_vocabulary() -> List[Dict]:
        """Igbo family member terms"""
        return [
            {"igbo": "nna", "english": "father", "pronunciation": "n-nah"},
            {"igbo": "nne", "english": "mother", "pronunciation": "n-neh"},
            {"igbo": "nwa", "english": "child", "pronunciation": "n-wah"},
            {"igbo": "nwa nwoke", "english": "son/boy", "pronunciation": "n-wah n-woh-keh"},
            {"igbo": "nwa nwaanyị", "english": "daughter/girl", "pronunciation": "n-wah n-wah-nyee"},
            {"igbo": "nwanne", "english": "sibling", "pronunciation": "n-wahn-neh"},
        ]
    
    @staticmethod
    def get_numbers() -> Dict[int, Dict]:
        """Igbo counting system"""
        return {
            1: {"igbo": "otu", "pronunciation": "oh-too"},
            2: {"igbo": "abụọ", "pronunciation": "ah-boo-oh"},
            3: {"igbo": "atọ", "pronunciation": "ah-taw"},
            4: {"igbo": "anọ", "pronunciation": "ah-naw"},
            5: {"igbo": "ise", "pronunciation": "ee-seh"},
            6: {"igbo": "isii", "pronunciation": "ee-see"},
            7: {"igbo": "asaa", "pronunciation": "ah-sah"},
            8: {"igbo": "asatọ", "pronunciation": "ah-sah-taw"},
            9: {"igbo": "itoolu", "pronunciation": "ee-toh-oh-loo"},
            10: {"igbo": "iri", "pronunciation": "ee-ree"},
        }
        """Essential Igbo phrases for beginners"""
        return [
            {
                "igbo": "Nnọọ",
                "english": "Hello/Welcome",
                "pronunciation": "n-naw-aw",
                "response": "Nnọọ / Ị bịala nọọ",
                "context": "Universal greeting - singular",
                "note": "Double ọ indicates lengthening"
            },
            {
                "igbo": "Nnọọnụ",
                "english": "Hello (plural)",
                "pronunciation": "n-naw-aw-noo",
                "response": "Nnọọnụ",
                "context": "Greeting multiple people"
            },
            {
                "igbo": "Ị bịala",
                "english": "Welcome",
                "pronunciation": "ee-bee-ah-lah",
                "response": "Ị bịala nọọ",
                "context": "Welcoming someone who just arrived",
                "literal": "You have come"
            },
            {
                "igbo": "Ụtụtụ ọma",
                "english": "Good morning",
                "pronunciation": "oo-too-too oh-mah",
                "response": "Ụtụtụ ọma",
                "context": "Morning greeting",
                "literal": "Good morning"
            },
            {
                "igbo": "Ehihie ọma",
                "english": "Good afternoon",
                "pronunciation": "eh-hee-hee-eh oh-mah",
                "response": "Ehihie ọma",
                "context": "Afternoon greeting"
            },
            {
                "igbo": "Mgbede ọma",
                "english": "Good evening",
                "pronunciation": "mgbeh-deh oh-mah",
                "response": "Mgbede ọma",
                "context": "Evening greeting"
            },
            {
                "igbo": "Ka ọ dị?",
                "english": "How are you?",
                "pronunciation": "kah oh dee",
                "response": "Ọ dị mma",
                "context": "Asking about wellbeing",
                "literal": "How is it?"
            },
            {
                "igbo": "Kedụ ka ị mere?",
                "english": "How are you? (more formal)",
                "pronunciation": "keh-doo kah ee meh-reh",
                "response": "A dị m mma",
                "context": "Formal wellbeing inquiry",
                "literal": "How did you do?"
            },
            {
                "igbo": "Ọ dị mma",
                "english": "I am fine/It is good",
                "pronunciation": "oh dee m-mah",
                "response": "Ọ dị mma",
                "context": "Response to greetings"
            },
            {
                "igbo": "A dị m mma",
                "english": "I am fine",
                "pronunciation": "ah dee m m-mah",
                "context": "Personal response to 'how are you'",
                "literal": "I am well"
            },
            {
                "igbo": "Daalụ",
                "english": "Thank you",
                "pronunciation": "dah-ah-loo",
                "response": "Ọ dị mma / Ọ nweghị ihe",
                "context": "Expressing gratitude"
            },
            {
                "igbo": "Biko",
                "english": "Please",
                "pronunciation": "bee-koh",
                "context": "Making polite requests"
            },
            {
                "igbo": "Aha m bụ...",
                "english": "My name is...",
                "pronunciation": "ah-hah m boo",
                "context": "Introduction",
                "literal": "My name is..."
            },
            {
                "igbo": "Gịnị bụ aha gị?",
                "english": "What is your name?",
                "pronunciation": "gee-nee boo ah-hah gee",
                "context": "Asking someone's name"
            },
            {
                "igbo": "Ka ọmesịa / Ka ọ dị",
                "english": "Goodbye",
                "pronunciation": "kah oh-meh-see-ah / kah oh dee",
                "response": "Ka ọmesịa",
                "context": "Parting phrase"
            },
            {
                "igbo": "Ka ọ bụrụ / Ka chi foo",
                "english": "Good night",
                "pronunciation": "kah oh boo-roo / kah chee foh",
                "response": "Ka chi foo",
                "context": "Night parting"
            }
        ]
    
    @staticmethod
    def get_family_vocabulary() -> List[Dict]:
        """Igbo family member terms"""
        return [
            {"igbo": "nna", "english": "father", "pronunciation": "n-nah"},
            {"igbo": "nne", "english": "mother", "pronunciation": "n-neh"},
            {"igbo": "nwa", "english": "child", "pronunciation": "n-wah"},
            {"igbo": "nwa nwoke", "english": "son/boy", "pronunciation": "n-wah n-woh-keh"},
            {"igbo": "nwa nwaanyị", "english": "daughter/girl", "pronunciation": "n-wah n-wah-nyee"},
            {"igbo": "nwanne", "english": "sibling", "pronunciation": "n-wahn-neh"},
            {"igbo": "nwanne nwoke", "english": "brother", "pronunciation": "n-wahn-neh n-woh-keh"},
            {"igbo": "nwanne nwaanyị", "english": "sister", "pronunciation": "n-wahn-neh n-wah-nyee"},
            {"igbo": "nne ochie", "english": "grandmother", "pronunciation": "n-neh oh-chee-eh"},
            {"igbo": "nna ochie", "english": "grandfather", "pronunciation": "n-nah oh-chee-eh"},
            {"igbo": "di", "english": "husband", "pronunciation": "dee"},
            {"igbo": "nwunye", "english": "wife", "pronunciation": "n-woo-nyeh"}
        ]
    
    @staticmethod
    def get_numbers() -> Dict[int, Dict]:
        """Igbo counting system (vigesimal - base 20)"""
        return {
            1: {"igbo": "otu", "pronunciation": "oh-too"},
            2: {"igbo": "abụọ", "pronunciation": "ah-boo-oh"},
            3: {"igbo": "atọ", "pronunciation": "ah-taw"},
            4: {"igbo": "anọ", "pronunciation": "ah-naw"},
            5: {"igbo": "ise", "pronunciation": "ee-seh"},
            6: {"igbo": "isii", "pronunciation": "ee-see"},
            7: {"igbo": "asaa", "pronunciation": "ah-sah"},
            8: {"igbo": "asatọ", "pronunciation": "ah-sah-taw"},
            9: {"igbo": "itoolu", "pronunciation": "ee-toh-oh-loo"},
            10: {"igbo": "iri", "pronunciation": "ee-ree"},
            20: {"igbo": "iri abụọ", "pronunciation": "ee-ree ah-boo-oh", "literal": "ten two"},
            30: {"igbo": "iri atọ", "pronunciation": "ee-ree ah-taw", "literal": "ten three"},
            100: {"igbo": "otu narị", "pronunciation": "oh-too nah-ree"},
            200: {"igbo": "narị abụọ", "pronunciation": "nah-ree ah-boo-oh"}
        }
    
    @staticmethod
    def get_days_of_week() -> List[Dict]:
        """Days of the week in Igbo"""
        return [
            {"igbo": "Ụbọchị Ụka", "english": "Sunday", "pronunciation": "oo-baw-chee oo-kah", "literal": "Church day"},
            {"igbo": "Mọnde", "english": "Monday", "pronunciation": "mon-deh"},
            {"igbo": "Tụzdee", "english": "Tuesday", "pronunciation": "tooz-deh"},
            {"igbo": "Wenezdee", "english": "Wednesday", "pronunciation": "weh-nehz-deh"},
            {"igbo": "Tọọzdee", "english": "Thursday", "pronunciation": "taw-awz-deh"},
            {"igbo": "Fraịdee", "english": "Friday", "pronunciation": "frai-deh"},
            {"igbo": "Satọdee", "english": "Saturday", "pronunciation": "sah-taw-deh"}
        ]
    
    @staticmethod
    def get_colors() -> List[Dict]:
        """Common colors in Igbo"""
        return [
            {"igbo": "ọcha", "english": "white", "pronunciation": "aw-chah"},
            {"igbo": "ojii", "english": "black", "pronunciation": "oh-jee"},
            {"igbo": "uhie", "english": "red", "pronunciation": "oo-hee-eh"},
            {"igbo": "akwụkwọ ndụ", "english": "green", "pronunciation": "ah-kwoo-kwaw n-doo", "literal": "color of living leaf"},
            {"igbo": "acha anụnụ anụnụ", "english": "blue", "pronunciation": "ah-chah ah-noo-noo ah-noo-noo"},
            {"igbo": "edo", "english": "yellow", "pronunciation": "eh-doh"}
        ]
    
    @staticmethod
    def get_grammar_rules() -> Dict[str, str]:
        """Key Igbo grammar rules"""
        return {
            "tone": "Igbo is highly tonal with high and low tones. Tone patterns affect meaning significantly: 'akwa' (cry/cloth/bed/bridge/egg) depending on tone.",
            "vowel_harmony": "Igbo has strict vowel harmony. Vowels are divided into two sets that don't mix in root words: [i, ọ, ụ] vs [e, a, o].",
            "dotted_vowels": "ị, ọ, ụ are distinct from i, o, u. These are produced with a more retracted tongue root (ATR distinction).",
            "word_order": "Basic word order is Subject-Verb-Object (SVO). However, focus constructions can change this order.",
            "pronouns": "Pronouns have different forms based on their grammatical role: m/mụ (I/me), gị (you), ya (he/she/it)",
            "verb_extensions": "Verbs can take extensions that modify meaning: -ta (completive), -rị (perfective), -kwa (also/again)",
            "no_articles": "Igbo has no definite/indefinite articles like English 'the' or 'a'.",
            "pluralization": "Plurals can be formed by: repeating the noun, using 'ndị' (people) before human nouns, or context.",
            "emphasis": "Word doubling creates emphasis or intensity: 'ọcha ọcha' (very white), 'ukwu ukwu' (very big)"
        }
    
    @staticmethod
    def get_cultural_notes() -> List[Dict]:
        """Important cultural context for Igbo language learners"""
        return [
            {
                "topic": "Greetings Protocol",
                "note": "Greetings are very important. Always greet elders first. Use 'Nnọọnụ' for plural/respect, even if greeting one elder."
            },
            {
                "topic": "Kola Nut (Ọjị)",
                "note": "Kola nut ceremony is central to Igbo culture. The phrase 'Onye wetara ọjị wetara ndụ' means 'He who brings kola brings life'."
            },
            {
                "topic": "Chi (Personal God)",
                "note": "Igbos believe in 'Chi' - personal deity/guardian spirit. Hence greetings like 'Ka chi foo' (may your chi bless you)."
            },
            {
                "topic": "Proverbs (Ilu)",
                "note": "Proverbs are highly valued in Igbo communication. They demonstrate wisdom and are used extensively in speeches and conversations."
            },
            {
                "topic": "Title System",
                "note": "Igbos have elaborate title systems (Nze, Ozo, Ichie, etc.). Address titled persons with their titles for respect."
            },
            {
                "topic": "Names and Meanings",
                "note": "Igbo names are deeply meaningful, often reflecting circumstances of birth, family hopes, or spiritual beliefs. Examples: Chukwuemeka (God has done well), Ngozi (Blessing)."
            },
            {
                "topic": "Four Market Days",
                "note": "Traditional Igbo week has 4 days based on market cycles: Eke, Orie, Afọ, Nkwọ. Many events and festivals follow this calendar."
            },
            {
                "topic": "Masquerade Culture",
                "note": "Masquerades (Mmanwụ) are important in Igbo tradition, representing ancestral spirits. Special vocabulary exists for this cultural practice."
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
        """Common mistakes English speakers make when learning Igbo"""
        return [
            {
                "mistake": "Confusing dotted and non-dotted vowels",
                "explanation": "ị/i, ọ/o, ụ/u are completely different sounds: 'ọnụ' (mouth) vs 'onu' (don't exist as word)",
                "tip": "Practice minimal pairs. ọ is like 'aw' in 'paw', o is like 'o' in 'go'"
            },
            {
                "mistake": "Ignoring tone",
                "explanation": "Same spelling, different tones = different meanings: 'akwa' can mean cry, cloth, bed, bridge, or egg",
                "tip": "Listen carefully to native speakers. Record yourself and compare. Tone is meaning."
            },
            {
                "mistake": "Violating vowel harmony",
                "explanation": "Mixing incompatible vowels in compounds: Can't mix {i,ọ,ụ} with {e,a,o} in native words",
                "tip": "Learn vowel sets. Most loan words don't follow this rule."
            },
            {
                "mistake": "Wrong pronoun forms",
                "explanation": "Using 'm' (I-subject) when 'mụ' (I-object) is needed or vice versa",
                "tip": "Subject pronouns: m, ị, o/ọ. Object pronouns: mụ, gị, ya"
            },
            {
                "mistake": "Dropping the gb sound",
                "explanation": "'Mgbede' (evening) pronounced as 'mede' - the 'gb' is one sound, not two",
                "tip": "Practice gb, kp, kw - these are single consonant units in Igbo"
            }
        ]
    
    @staticmethod
    def get_learning_path() -> List[Dict]:
        """Recommended learning progression for Igbo"""
        return [
            {
                "level": "Beginner",
                "units": [
                    "Basic Greetings and Introductions",
                    "Numbers 1-100",
                    "Family Members",
                    "Common Objects",
                    "Basic Pronouns and Simple Verbs"
                ],
                "xp_required": 0
            },
            {
                "level": "Elementary",
                "units": [
                    "Days and Time Expressions",
                    "Colors and Descriptions",
                    "Food and Eating",
                    "Present Tense Structures",
                    "Basic Questions"
                ],
                "xp_required": 500
            },
            {
                "level": "Intermediate",
                "units": [
                    "Past and Future Tenses",
                    "Market and Shopping",
                    "Travel and Directions",
                    "Body Parts and Health",
                    "Cultural Practices"
                ],
                "xp_required": 1500
            },
            {
                "level": "Advanced",
                "units": [
                    "Proverbs and Idioms (Ilu)",
                    "Complex Verb Extensions",
                    "Formal and Ceremonial Language",
                    "Traditional Poetry and Songs",
                    "Dialect Variations"
                ],
                "xp_required": 3000
            }
        ]
    
    @staticmethod
    def get_proverbs() -> List[Dict]:
        """Common Igbo proverbs (Ilu)"""
        return [
            {
                "igbo": "Onye wetara ọjị wetara ndụ",
                "english": "He who brings kola nut brings life",
                "meaning": "Emphasizes the importance of kola nut in Igbo culture and hospitality"
            },
            {
                "igbo": "Ihe ehi hụrụ gbalaba ọsọ, bụ ihe atụrụ hụrụ na-ata ahịhịa",
                "english": "What the cow saw and ran away from, the sheep saw and continued grazing",
                "meaning": "Different people react differently to situations; what scares one may not scare another"
            },
            {
                "igbo": "Onye ajụjụ anaghị efu ụzọ",
                "english": "He who asks questions does not lose his way",
                "meaning": "Don't be afraid to ask for help or directions"
            },
            {
                "igbo": "Akụkọ ụka bụ egwuregwu ụmụaka",
                "english": "Storytelling is children's play/entertainment",
                "meaning": "Stories are important for teaching and entertaining children"
            },
            {
                "igbo": "Ọ bụghị maka na mmiri dị na mba ọzọ ka ji ama",
                "english": "It's not because water is in another land that it's bitter",
                "meaning": "Don't judge something negatively just because it's foreign or different"
            },
            {
                "igbo": "Otu onye tụọ izu, o kwụọ ọtọ",
                "english": "When one person thinks, he stands straight",
                "meaning": "Two heads are better than one; consulting others leads to better decisions"
            }
        ]
    
    @staticmethod
    def get_food_vocabulary() -> List[Dict]:
        """Common Igbo foods and dishes"""
        return [
            {"igbo": "ji", "english": "yam", "pronunciation": "jee"},
            {"igbo": "akpụ", "english": "pounded yam", "pronunciation": "ah-kpoo"},
            {"igbo": "ofe", "english": "soup", "pronunciation": "oh-feh"},
            {"igbo": "ofe nsala", "english": "white soup", "pronunciation": "oh-feh n-sah-lah"},
            {"igbo": "ofe onugbu", "english": "bitter leaf soup", "pronunciation": "oh-feh oh-noo-gboo"},
            {"igbo": "abacha", "english": "African salad", "pronunciation": "ah-bah-chah"},
            {"igbo": "nkwobi", "english": "spicy cow foot", "pronunciation": "n-kwoh-bee"},
            {"igbo": "ụgba", "english": "ukwa/breadfruit", "pronunciation": "oo-gbah"},
            {"igbo": "ọka", "english": "corn/maize", "pronunciation": "aw-kah"},
            {"igbo": "akara", "english": "bean cakes", "pronunciation": "ah-kah-rah"}
        ]
    
    @staticmethod
    def get_common_verbs() -> List[Dict]:
        """Essential Igbo verbs"""
        return [
            {"igbo": "je", "english": "go", "pronunciation": "jeh"},
            {"igbo": "bịa", "english": "come", "pronunciation": "bee-ah"},
            {"igbo": "nọọ", "english": "stay/sit", "pronunciation": "naw-aw"},
            {"igbo": "kwụ", "english": "stand", "pronunciation": "kwoo"},
            {"igbo": "rie", "english": "eat", "pronunciation": "ree-eh"},
            {"igbo": "ṅụọ", "english": "drink", "pronunciation": "noo-aw"},
            {"igbo": "mara", "english": "know", "pronunciation": "mah-rah"},
            {"igbo": "hụ", "english": "see", "pronunciation": "hoo"},
            {"igbo": "nụ", "english": "hear", "pronunciation": "noo"},
            {"igbo": "gwa", "english": "tell/say", "pronunciation": "gwah"},
            {"igbo": "zụọ", "english": "buy", "pronunciation": "zoo-aw"},
            {"igbo": "ree", "english": "sell", "pronunciation": "reh-eh"}
        ]