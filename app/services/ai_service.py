import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


async def generate_ai_response(question: str):

    response = await client.aio.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=question
    )

    return response.text
