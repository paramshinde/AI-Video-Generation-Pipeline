import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_script(topic):
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
Write a 45-second engaging YouTube script about {topic}.

Rules:
- Strong hook in first line
- Short sentences
- Storytelling tone
- Keep it simple and engaging
- End with a thought-provoking line
"""



    response = model.generate_content(prompt)
    return response.text
