from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int
    password: str

class UserResponse(BaseModel):
    name: str
    age: int

@app.post("/users/", response_model=UserResponse)
async def create_user(user: User):
    return {
      "message": "User created successfully",
      "data": {
            "name": user.name,
            "age": user.age
        }
    }