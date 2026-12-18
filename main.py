from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello, Aarti!"}

@app.get("/add/{num1}/{num2}")
def add(num1: int, num2: int):
    result = num1 + num2
    return {"result": result}