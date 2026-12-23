from jose import jwt,JWTError
from datetime import datetime,timedelta, timezone
from fastapi import HTTPException,Depends
from fastapi.security import OAuth2PasswordBearer

SECRECT_KEY = "key"
ALGO = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

def create_token(data:dict):
  to_encode = data.copy()
  expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
  to_encode.update({'exp':expire})
  return jwt.encode(to_encode,SECRECT_KEY,algorithm=ALGO)

def verify_token(token:str = Depends(oauth2_schema)):
  try:
    payload = jwt.decode(token,SECRECT_KEY,algorithms=ALGO)
    return payload
  except JWTError:
    raise HTTPException(status_code=400,detail="Invalid token")
