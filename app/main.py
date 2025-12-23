from fastapi import FastAPI, HTTPException, Depends, Header, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from pydantic import BaseModel
from app.services.search_service import fetch_market_data
from app.services.ai_service import generate_trade_report
from app.config import settings
import traceback

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title="Trade Opportunities API", description="Market analysis API")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

async def verify_token(x_api_token: str = Header(...)):
    if x_api_token != settings.API_SECRET_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid API Token")

class AnalysisResponse(BaseModel):
    sector: str
    report_markdown: str

@app.get("/analyze/{sector}", response_model=AnalysisResponse)
@limiter.limit("5/minute")
async def analyze_sector(request: Request, sector: str, authorized: bool = Depends(verify_token)):
    # 1. Try to get market data
    try:
        market_data = await fetch_market_data(sector)
    except Exception as e:
        market_data = f"Search Failed: {str(e)}"

    # 2. Try to generate AI Report
    try:
        report = await generate_trade_report(sector, market_data)
        return AnalysisResponse(sector=sector, report_markdown=report)
    except Exception as e:
        # THIS IS THE FIX: We return the specific error message to you
        error_msg = f"CRITICAL ERROR: {str(e)}\n\nTraceback: {traceback.format_exc()}"
        print(error_msg) # Print to terminal too
        return AnalysisResponse(sector=sector, report_markdown=error_msg)