import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    SECRET_KEY: str = os.getenv("SECERET_KEY")
    ORIGIN: list = os.getenv("ORIGIN")
    DB_URL: str = os.getenv("DB_URL")

     
settings = Settings() 