from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError

# Load environment variables
load_dotenv()
client = genai.Client()

def generate_ai_response(prompt: str, model: str, system_instruction: str) -> str:
    """Calls the Gemini API and returns the response text, or raises a ServerError."""
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
        )
    )
    return response.text
