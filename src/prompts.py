def mcq_prompt(topic, num_questions, grade, difficulty="Medium"):
    return f"""
Generate EXACTLY {num_questions} multiple-choice questions - no more, no less.
Topic: {topic}
Grade level: {grade}
Difficulty: {difficulty}

CRITICAL INSTRUCTIONS:
- You MUST generate EXACTLY {num_questions} questions
- Do NOT generate {num_questions + 1} or {num_questions - 1} questions
- Generate PRECISELY {num_questions} questions as specified

Return ONLY valid JSON in this format:
[
  {{
    "question": "",
    "options": {{
      "A": "",
      "B": "",
      "C": "",
      "D": ""
    }},
    "answer": "A",
    "explanation": "Short, simple explanation suitable for grade {grade}."
  }}
]

Rules:
- Explanation must be 1–2 lines max
- Use simple language
- Questions must match the {difficulty} difficulty
- Exactly 4 options
- No extra text outside JSON
- ARRAY MUST CONTAIN EXACTLY {num_questions} ITEMS
"""