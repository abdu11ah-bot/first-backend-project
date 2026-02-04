import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./restart.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY","phantom_key")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES = 30  # 30 minutes 
    DEBUG = True

settings = Settings()
    