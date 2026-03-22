import os
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()

MAX_RETRIES = 3

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment.")
    return genai.Client(api_key=api_key)


def generate_with_retry(client, model, prompt):
    delay = 3

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )
            return response.text

        except Exception as e:
            if attempt == MAX_RETRIES:
                raise RuntimeError("Gemini service unavailable") from e

            print(f"\n⚠️ Gemini overloaded (attempt {attempt}/{MAX_RETRIES})")
            print(f"⏳ Retrying in {delay} seconds...\n")
            time.sleep(delay)
            delay *= 2  # exponential backoff
