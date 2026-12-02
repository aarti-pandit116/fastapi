from fastapi import FastAPI
import sqlite3

app = FastAPI()

connection = sqlite3.connect("test.db",check_same_thread=False)
cursor = connection.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS todos (
    id INTEGER PRIMARY KEY,
    title TEXT,
    isCompleted INTEGER DEFAULT 0
    )
''') 

connection.commit()

@app.get("/")
def home():
    return {"message": "Sqlite connected successfully!"}