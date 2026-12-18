from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


#Allowed CORS origins
origin = [
    "http://127.0.0.1:8000/",
]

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