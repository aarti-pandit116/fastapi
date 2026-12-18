from fastapi import FastAPI,HTTPException,Depends,Header 
from jose import jwt
from datetime import datetime,timedelta
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from passlib.context import CryptContext 

app = FastAPI()

#JWT Config
MY_SECRET_KEY = "mysecretkey"
algorithm = "HS256"
ACCESS_TOKEN_EXPIRY_MINUTES = 30

#Password Hashing setup
pwd_context = CryptContext(schemes=["bcrypt"])

#OAuthSetup
oAuth2_schema = OAuth2PasswordBearer(tokenUrl = "login")

#Dummy user db
fake_user_db = {
    "admin":{
        "username" : "admin",
        "hashed_password" :  pwd_context.hash("1234")
    } 
}

#Hash password
def hash_passord(password:str):
    return pwd_context.hash(password)

#Verify Password
def verify_password(plain_password,hashed_password):
     return pwd_context.verify(plain_password,hashed_password)
      
def create_token(data: dict):
    to_encode = data.copy()
    print(to_encode)
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, MY_SECRET_KEY, algorithm=algorithm)
    return token

#Login Normal OAuth Form
@app.post("/login")
def login(form_data : OAuth2PasswordRequestForm = Depends()):
    user = fake_user_db.get(form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid username or password")
    if not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid username or password")
    
    access_token = create_token(data={"sub": user["username"]})
    return {"access_token": access_token, "token_type": "bearer"}
    
       
#Token verification
def verify_token(token: str = Depends(oAuth2_schema)):
    try:
        payload = jwt.decode(token, MY_SECRET_KEY, algorithms=[algorithm])
        return payload
    except jwt.JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
     

#Secure Route
@app.get("/secure")
def secure(payload: dict = Depends(verify_token)):
    return {"message": "This is a secure route", "user": payload["sub"]}

