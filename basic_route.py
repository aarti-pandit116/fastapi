from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

#CREATE USER POST ROUTE
@app.post("/create-user")
async def create_user(user: User):
    return {"message": "User created successfully", "user": user}


#HOME ROUTE 
@app.get("/")
async def home():
    return {"message": "Welcome to the FastAPI application!"}


#ABOUT ROUTE
@app.get("/about")
async def about():
    return {"message": "This is about page."}

#USER ROUTE params
@app.get("/users")
async def get_user(name : str = None ):
    return {"Name": name}

#PRODUCT ROUTE WITH DEFAULT PARAMS 
@app.get("/products")
async def get_product(product_id : int = 10 ):
    return {"Product ID": product_id}


#ITEM ROUTE WITH PATH PARAMS
@app.get("/items")
async def get_item(name: str, price: float):
    return {"Item Name": name, "Price": price}

# @app.get("/users/{user_id}")
# async def get_user(user_id: int):
#     return {"user_id": user_id}
