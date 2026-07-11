import os
from dotenv import load_dotenv
from google import genai

from modules.prompts import build_email_prompt

# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_email(name, interest):
    prompt = build_email_prompt(name, interest)

    response = client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=prompt,
    )

    return response.text