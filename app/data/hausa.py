course_data = {
    "language_code": "ha",
    "language_name": "Hausa",
    "title": "Hausa for Beginners",
    "description": "Learn basic Hausa greetings and everyday phrases.",
    "units": [
        {
            "title": "Basic Greetings",
            "order_index": 1,
            "xp_required": 0,
            "lessons": [
                {
                    "title": "Greetings",
                    "description": "Learn how to greet people in Hausa.",
                    "order_index": 1,
                    "bubbles": [
                        {
                            "title": "Introduction",
                            "order_index": 1,
                            "steps": [
                                {
                                    "type": "listen",
                                    "question": "Tap what you hear:",
                                    "options": [
                                        {"text": "Sannu", "correct": False},
                                        {"text": "Ina kwana", "correct": True},
                                        {"text": "Lafiya lau", "correct": False}
                                    ],
                                    "answer": "Ina kwana",
                                    "audioText": "Ina kwana",
                                    "audioUrl": "https://actions.google.com/sounds/v1/alarms/beep_short.ogg"
                                },
                                {
                                    "type": "match",
                                    "question": "Tap on the matching pair",
                                    "pairs": [
                                        {"id": "h1", "pairId": "morning", "label": "Ina kwana", "language": "hausa"},
                                        {"id": "e1", "pairId": "morning", "label": "Good morning", "language": "english"},
                                        {"id": "h2", "pairId": "hello", "label": "Sannu", "language": "hausa"},
                                        {"id": "e2", "pairId": "hello", "label": "Hello", "language": "english"},
                                        {"id": "h3", "pairId": "fine", "label": "Lafiya lau", "language": "hausa"},
                                        {"id": "e3", "pairId": "fine", "label": "I'm fine", "language": "english"}
                                    ]
                                },
                                {
                                    "type": "chat",
                                    "question": "A guest walks into your home. What should you say?",
                                    "options": [
                                        {"label": "Ina kwana (Hello)", "isCorrect": False},
                                        {"label": "Nagode (Thank you)", "isCorrect": False},
                                        {"label": "Sannu da zuwa (Welcome)", "isCorrect": True}
                                    ]
                                }
                            ]
                        }
                    ]
                }
            ]
        }
    ]
}
