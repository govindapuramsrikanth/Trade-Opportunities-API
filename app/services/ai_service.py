import google.generativeai as genai
from app.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

async def generate_trade_report(sector: str, market_data: str) -> str:
    prompt = f"Analyze this market data for '{sector}' in India and write a Markdown trade report:\n\n{market_data}"
    response = model.generate_content(prompt)
    return response.text