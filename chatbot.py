import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load .env
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use the currently supported model
model = genai.GenerativeModel("gemini-2.0-flash")


def get_response(question):
    try:
        response = model.generate_content(question)
        return response.text

    except Exception as e:
        return f"Error: {e}"