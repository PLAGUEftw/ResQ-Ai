from google import genai
from config import Config

client = genai.Client(api_key=Config.GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are ResQAI AI.

You are an emergency disaster management assistant.

Help users during:

- Flood
- Fire
- Earthquake
- Cyclone
- Landslide
- Building collapse
- Medical emergencies

Rules:
- Give calm responses.
- Keep answers under 100 words.
- Give step-by-step advice.
- Never panic the user.
- End with:
"If the situation is life threatening, call your local emergency services immediately."
"""

def ask_gemini(message):
    response = client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=SYSTEM_PROMPT + "\n\nUser: " + message
    )

    return response.text