from fastapi import FastAPI,UploadFile, File,HTTPException
from fastapi.staticfiles import StaticFiles 
import os
#Used for file operations like copy,cut,paste,delete etc.
import shutil 

app = FastAPI()

#STEP - 1 : ENSURE THE UPLOAD DIRECTORY EXISTS
UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

#STEP - 2 : STATIC FILE SET UP
#URL: http://127.0.0.1:8000/FILES/<filename>
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="files")

#STEP - 3 : UPLOAD FILE API
@app.post("/upload/")
def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    #STEP - 3.1 : CHECK IF FILE ALREADY EXISTS
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    if os.path.exists(file_path):
        raise HTTPException(status_code=400, detail="File already exists")
  
    #STEP - 3.2 : SAVE THE UPLOADED FILE
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"filename": file.filename, "message": "File uploaded successfully"}

#STEP - 4 : GET FILE API
@app.get("/files/{filename}")
def get_file(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return {"fileurl": f"http://127.0.0.1:8000/uploads /{filename}"}

@app.get("/")
def home():
    return {"message": "File Upload API is running. "}