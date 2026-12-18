from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/posts")
def get_posts():
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    data = response.json()
    return data

@app.get("/posts/{post_id}")
def get_post_by_id(post_id: int):
    response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
    data = response.json()
    return data