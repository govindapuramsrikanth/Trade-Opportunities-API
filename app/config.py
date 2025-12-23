import os
from pydantic import BaseModel

class Settings(BaseModel):
    # We will add your real key in the next step
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "AIzaSyAUQQsPvz2oiu5Snqhb947P99DxTG_Oqoo")
    API_SECRET_TOKEN: str = "appscrip-secret-token"
    MAX_SEARCH_RESULTS: int = 5

settings = Settings()


