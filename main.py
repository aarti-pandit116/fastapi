import time
from fastapi import fastapi

app = FastAPI()

@app.get("/")
async def home():
    await asyncio.sleep(3)
    return{
        "message":"Async operation"
    }