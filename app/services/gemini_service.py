import google.generativeai as genai
from app.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")


def generate_reply(text: str):
    if not text:
        return "لم أسمع شيئاً، هل يمكنك التكرار؟"

    response = model.generate_content(text)
    return response.text
