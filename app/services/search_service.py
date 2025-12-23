from duckduckgo_search import DDGS
import logging

logger = logging.getLogger("uvicorn")

async def fetch_market_data(sector: str) -> str:
    query = f"{sector} sector trade opportunities market analysis India 2024"
    results_text = ""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        if not results: return "No data found."
        for idx, res in enumerate(results):
            results_text += f"Source {idx+1}: {res['title']} - {res['body']}\n"
        return results_text
    except Exception as e:
        return f"Error: {str(e)}"