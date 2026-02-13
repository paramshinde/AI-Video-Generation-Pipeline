import os
import google.generativeai as genai
from dotenv import load_dotenv
import json
import re

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_metadata(topic):

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    For the YouTube topic: {topic}

    Generate:
    1. SEO optimized catchy title
    2. 200-word description
    3. 15 hashtags

    IMPORTANT:
    Return ONLY valid JSON in this format:

    {{
        "title": "...",
        "description": "...",
        "tags": ["tag1", "tag2", "..."]
    }}

    No markdown. No explanation.
    """

    response = model.generate_content(prompt)
    text = response.text

    match = re.search(r'\{.*\}', text, re.DOTALL)

    if not match:
        raise ValueError("No valid JSON found in Gemini response")

    json_text = match.group(0)

    data = json.loads(json_text)

    # Normalize safely
    title = data.get("title", f"{topic} Explained")
    description = data.get("description", "AI generated video.")

    tags = data.get("tags") or data.get("hashtags") or []

    # If tags came as string
    if isinstance(tags, str):
        tags = [t.strip("# ") for t in tags.split()]

    # Guarantee list
    if not isinstance(tags, list):
        tags = ["AI", topic]

    return {
        "title": title,
        "description": description,
        "tags": tags
    }
