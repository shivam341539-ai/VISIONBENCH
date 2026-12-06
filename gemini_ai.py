
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def analyze_chart(image_path, question):

    if not API_KEY:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    client = genai.Client(api_key=API_KEY)

    with open(image_path, "rb") as image_file:
        image_bytes = image_file.read()

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type="image/png"
    )

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            question,
            image_part
        ]
    )

    return response.text
