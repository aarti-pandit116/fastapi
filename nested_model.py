from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Address(BaseModel):
    city: str
    pin_code: int

class User(BaseModel):
    name: str
    age: int
    address: Address

#CREATE USER POST ROUTE
@app.post("/create-user")
async def create_user(user: User):
    return {"message": "User created successfully", "user": user}

