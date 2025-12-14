from google import genai
from config import settings
from google.adk.tools import google_search_tool, google_api_tool
from google.adk.agents import LlmAgent, BaseAgent, Agent

client = genai.Client(api_key=settings.GOOGLE_API_KEY)

async def ask_ai(prompt: str):
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )
    return response.text
