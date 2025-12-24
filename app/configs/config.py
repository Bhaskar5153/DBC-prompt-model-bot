import os
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """
    Application settings configuration.
    """
    GOOGLE_API_KEY = os.getenv(key="GOOGLE_API_KEY")

settings = Settings()

