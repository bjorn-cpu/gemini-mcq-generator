from gemini_client import get_gemini_client, generate_with_retry
from prompts import mcq_prompt
from quiz_engine import run_quiz
from utils import repair_json, fallback_questions

def show_summary(score, results):
    print("\n--- Quiz Summary ---")
    print(f"Score: {score}/{len(results)}\n")

    for i, r in enumerate(results, start=1):
        status = "✔" if r["is_correct"] else "✘"
        print(f"{i}. {status} {r['question']}")
        print(f"   Your Answer: {r['user_answer']} | Correct: {r['correct_answer']}")
        print(f"   Explanation: {r['explanation']}\n")

    print("\nOptions:")
    print("1. Retry Quiz")
    print("2. Exit")
    choice = input("Select option (1/2): ").strip()
    return choice

def main():
    client = get_gemini_client()

    while True:
        topic = input("\nEnter quiz topic: ")
        grade = input("Enter grade level: ")
        difficulty = input("Difficulty (Easy/Medium/Hard): ").capitalize()
        num_questions = int(input("Number of questions: "))

        prompt = mcq_prompt(topic, num_questions, grade, difficulty)

        try:
            raw = generate_with_retry(
                client,
                model="gemini-2.5-flash",
                prompt=prompt
            )
            questions = repair_json(raw)

        except Exception:
            print("\n⚠️ Gemini unavailable. Using offline questions.\n")
            questions = fallback_questions()

        score, results = run_quiz(questions)
        choice = show_summary(score, results)

        if choice == "2":
            print("\n👋 Exiting quiz. Goodbye!")
            break

if __name__ == "__main__":
    main()
