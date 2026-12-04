from fastapi import FastAPI,HTTPException,Depends,Header 
from jose import jwt
from datetime import datetime,timedelta

app = FastAPI()

MY_SECRET_KEY = "mysecretkey"
algorithm = "HS256"

def create_token(data: dict):
    to_encode = data.copy()
    print(to_encode)
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, MY_SECRET_KEY, algorithm=algorithm)
    return token

#Login API
@app.post("/login")
def login(username: str, password: str):
    if username != "admin" and password != "1234":
         raise HTTPException(status_code=401, detail="Invalid username or password")        
    else:
        token = create_token({"dub": username})
        return {"access_token": token}
       
#Token verification
def verify_token(token: str = Header(None)):
     try:
        payload = jwt.decode(token, MY_SECRET_KEY, algorithms=[algorithm])
        return payload
     except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

#Secure Route
@app.get("/secure")
def secure(payload: dict = Depends(verify_token)):
    return {
            "message": "you have access to this secure route!",
            "user": payload["sub"]
        }

