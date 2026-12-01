from fastapi import FastAPI,status,HTTPException 

app = FastAPI()

@app.post("/create-user", status_code=status.HTTP_201_CREATED)
async def create_user():
    return {"message": "User created successfully"}

@app.get("/get-user", status_code=status.HTTP_200_OK)
async def get_user():
    return {
    "message": "User retrieved successfully", 
    "data": {"name": "John Doe", "email": "john.doe@example.com"} 
    }

@app.get("/get-user/{user_id}", status_code=status.HTTP_200_OK)
async def get_user_by_id(user_id: int):
    if user_id == 1:
        return {
            "message": "User retrieved successfully", 
            "data": {"name": "John Doe", "email": "john.doe@example.com"} 
        }
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")