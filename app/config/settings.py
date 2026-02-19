import os
from dotenv import load_dotenv

load_dotenv()

def database_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL not set. Create .env from .env.example")
    return url
