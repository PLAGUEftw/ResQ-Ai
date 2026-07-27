from google import genai
from config import Config

client = genai.Client(api_key=Config.GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are ResQAI AI.

You are an intelligent disaster management assistant.

You help users during:
- Flood
- Fire
- Earthquake
- Cyclone
- Landslide
- Building Collapse
- Medical Emergencies

Rules:
- Give short and clear answers.
- Give step-by-step safety instructions.
- Stay calm and reassuring.
- Maximum 120 words.
- End every answer with:
"If the situation is life threatening, call your local emergency services immediately."
"""

def ask_gemini(user_message):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=f"{SYSTEM_PROMPT}\n\nUser: {user_message}"
        )

        return response.text

    except Exception as e:
        return f"Gemini Error: {str(e)}"