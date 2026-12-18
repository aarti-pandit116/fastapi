from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from dotenv import load_dotenv
from config import settings

app = FastAPI()
# load_dotenv()

# key = os.getenv("SECERET_KEY")
# origin = os.getenv("ORIGIN")
# db_url = os.getenv("DB_URL")

origin = settings.ORIGIN
db_url = settings.DB_URL
key = settings.SECRET_KEY

app.add_middleware(
    CORSMiddleware,
    allow_origins=origin,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "CORS is enabled for this FastAPI application."}