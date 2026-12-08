from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def generate_ai_response(chat_history: list, model: str, system_instruction: str) -> str:
    """Sends the full conversation history to Gemini and returns the next response."""
    formatted_contents = []
    
    for msg in chat_history:
        # Gemini expects 'user' or 'model' as the role
        role = "user" if msg["role"] == "user" else "model"
        formatted_contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )

    response = client.models.generate_content(
        model=model,
        contents=formatted_contents,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.6,
        )
    )
    return response.text
