import os
from dotenv import load_dotenv
from pathlib import Path



dotenv_path = Path(".env")
load_dotenv(dotenv_path=dotenv_path)



class Settings:
    
    #auth family
    SECRET_KEY: str = str(os.getenv("SECRET_KEY"))
    ALGORITHM: str = str(os.getenv("ALGORITHM"))
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", 7))
    ACCESS_TOKEN_EXPIRE: int = int(os.getenv("ACCESS_TOKEN", 30))
    
    
    GOOGLE_API_KEY: str = str(os.getenv("GOOGLE_API_KEY"))
    
settings = Settings()