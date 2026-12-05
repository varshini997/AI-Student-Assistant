
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini AI
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.8-flash"


def ask_ai(question):
    """Generate an academic response using Gemini AI."""

    prompt = f"""
    You are an AI Student Assistant designed to help college students.

    Your responsibilities:
    1. Answer academic questions.
    2. Explain difficult concepts in simple language.
    3. Summarize study topics.
    4. Help students prepare for examinations.

    Give clear, accurate and student-friendly answers.

    Student's question:
    {question}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
