def mcq_prompt(topic, num_questions, grade, difficulty="Medium"):
    return f"""
Generate {num_questions} multiple-choice questions
on the topic: {topic}
for grade level: {grade}
with {difficulty} difficulty

Return ONLY valid JSON:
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
- 1–2 line explanation
- Use simple language
- Exactly 4 options
- No extra text outside JSON
"""
