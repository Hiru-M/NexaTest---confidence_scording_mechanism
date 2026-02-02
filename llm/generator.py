# llm/generator.py

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

USE_LLM = True  # 🔴 OFF by default

MODEL_NAME = "models/gemini-2.5-flash"

if USE_LLM:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_answer(question: str) -> str:
    if not USE_LLM:
        return f"[MOCK ANSWER] This is a placeholder answer for: {question}"

    try:
        prompt = f"""
        Answer the following question clearly and factually.

        Question:
        {question}
        """

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text.strip()

    except Exception as e:
        return f"LLM error: {str(e)}"
