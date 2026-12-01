from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = []

class User(BaseModel):
    id: int
    name: str
    age: int

@app.post("/users/")
async def create_user(user: User):
    users.append(user)
    return {
        "message": "User created successfully", 
        "data": user
    }

@app.get("/users/")
async def get_users():
    return {
        "users": users
    }

@app.put("/users/{user_id}")
async def update_user(user_id: int, user: User,notify:bool = False):
    if user_id < len(users):
        users[user_id] = user
        return {
            "message": "User updated successfully", 
            "notify": notify,   
            "data": user
        } 
    return {
        "message": "User not found"
    }