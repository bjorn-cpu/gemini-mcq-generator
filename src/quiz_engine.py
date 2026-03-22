def run_quiz(questions):
    score = 0
    results = []

    print("\n--- Quiz Started ---\n")

    for index, q in enumerate(questions, start=1):
        print(f"Q{index}: {q['question']}")
        for key, value in q["options"].items():
            print(f"  {key}. {value}")

        user_answer = input("\nYour answer (A/B/C/D): ").strip().upper()
        while user_answer not in ["A", "B", "C", "D"]:
            user_answer = input("Invalid choice. Enter A, B, C, or D: ").strip().upper()

        correct = user_answer == q["answer"]
        if correct:
            score += 1
            print("✔ Correct!\n")
        else:
            print("✘ Incorrect\n")

        results.append({
            "question": q["question"],
            "user_answer": user_answer,
            "correct_answer": q["answer"],
            "explanation": q.get("explanation", "No explanation provided."),
            "is_correct": correct
        })

    return score, results
