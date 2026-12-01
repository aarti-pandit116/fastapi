from fastapi import FastAPI,Depends,Header,HTTPException

app = FastAPI()

def verify_token(token:str = Header(None)):
    if token != "mysecrettoken":
        raise HTTPException(status_code=401,detail="Invalid Token")
    return {
      "message":"User verified successfully"
    }

@app.get("/secure-data")
async def secure_data(user = Depends(verify_token)):
    return {
      "message":"Secure data accessed successfully",
    }

# def get_current_user():
#     return {
#         "username":"Aarti",
#     }

# @app.get("/profile")
# async def profile(user = Depends(get_current_user)):
#     return user

# @app.get("/dashboard")
# async def dashboard(user = Depends(get_current_user)):
#     return user

# def common_logic():
#   return {
#     "message":"This is common logic"
#   }

# @app.get("/")
# async def home(data = Depends(common_logic)):
#     return data