from fastapi import FastAPI,HTTPException 
from fastapi.responses import JSONResponse 

app = FastAPI()

class UserNotFoundException(Exception):
  def __init__(self,name:str):
    self.name = name

@app.exception_handler(UserNotFoundException)
async def user_not_found_handler(request,exc:UserNotFoundException):
  return JSONResponse(
    status_code = 404, 
    content = {
      "status":"error",
      "message":f"User {exc.name} not found"
    }
  )

@app.get("/user/{name}")
async def user(name:str):
  if name != "aarti":
    raise UserNotFoundException(name)
  return{
    "name":name
  }
    
@app.get("/get-user/{user_id}")
async def create_user(user_id : int):
  if user_id != 1:
    raise HTTPException(
      status_code = 404,
      deatils="User not found"
    )
  return{
    "id": 1,
    "name":"aarti"
  }