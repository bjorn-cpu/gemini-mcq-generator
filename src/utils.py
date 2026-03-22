import json
import re

def repair_json(text):
    """
    Attempts to extract and repair JSON array from Gemini output
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\[.*\]", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass
    raise ValueError("JSON repair failed")


def fallback_questions():
    return [
        {
            "question": "What is the largest planet in our solar system?",
            "options": {
                "A": "Earth",
                "B": "Mars",
                "C": "Jupiter",
                "D": "Saturn"
            },
            "answer": "C",
            "explanation": "Jupiter is the largest planet in our solar system, with a diameter of about 142,984 km."
        },
        {
            "question": "Which organ helps humans breathe?",
            "options": {
                "A": "Heart",
                "B": "Lungs",
                "C": "Brain",
                "D": "Stomach"
            },
            "answer": "B",
            "explanation": "The lungs are responsible for exchanging oxygen and carbon dioxide during breathing."
        },
        {
            "question": "Which part of a plant makes food?",
            "options": {
                "A": "Root",
                "B": "Stem",
                "C": "Leaf",
                "D": "Flower"
            },
            "answer": "C",
            "explanation": "Leaves contain chlorophyll and carry out photosynthesis, producing food for the plant."
        },
        {
            "question": "What force pulls objects toward Earth?",
            "options": {
                "A": "Magnetism",
                "B": "Gravity",
                "C": "Friction",
                "D": "Energy"
            },
            "answer": "B",
            "explanation": "Gravity is the force that attracts objects toward the center of the Earth."
        }
    ]
