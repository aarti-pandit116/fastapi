from fastapi import FastAPI,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from database import engine,SessionLocal
import models,schemas
from database import engine
from auth import create_token,verify_token

models.Base.metadata.create_all(bind = engine)

app = FastAPI()

#DB 
def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()

@app.post("/login")
def login():
  return{
    "access_token":create_token({"user":"admin"}),
    "token_type":"bearer"
  }

@app.post("/blogs",response_model=schemas.BlogResponse)
def create_blog(blog:schemas.BlogCreate,db : Session = Depends(get_db),user = Depends(verify_token)):
  new_blog = models.Blog(
    title = blog.title,
    content = blog.content
  )
  db.add(new_blog)
  db.commit()
  db.refresh(new_blog)
  return new_blog

#Read all blogs
@app.get("/blogs",response_model=schemas.BlogResponse)
def get_blogs(
  page:int = 1,
  limit:int = 5,
  search:str = Query(default=""),
  db:Session = Depends(get_db)):

  query = db.query(models.Blog)
  if search:
    query = query.filter(models.Blog.title.ilike(f"%{search}%"))

  total = query.count()
  start = (page -1) * limit
  blog = query.offset(start).limit(limit).all()

  if not blog:
    raise HTTPException(status_code=404,detail="Not found")
  return {
    "page":page,
    "limit":limit,
    "total": total,
    "blogs":blog
  }


#Update blog
@app.put("/blogs/{id}",response_model=schemas.BlogResponse)
def update_blog(id:int,blog:schemas.BlogCreate,db:Session = Depends(get_db),user = Depends(verify_token)):
  existing_blog = db.query(models.Blog).filter(models.Blog.id == id).first()
  if not existing_blog:
    raise HTTPException(status_code=404,detail="Not found")

  existing_blog.title = blog.title
  existing_blog.content = blog.content
  db.commit()
  return existing_blog

#delete blog
@app.delete("/blogs/{id}",response_model=schemas.BlogResponse)
def update_blog(id:int,db:Session = Depends(get_db),user = Depends(verify_token)):

  blog = db.query(models.Blog).filter(models.Blog.id == id).first()

  if not blog:
    raise HTTPException(status_code=404,detail="Not found")
  
  db.delete(blog)
  db.commit()
  db.refresh(blog)
  return {
      "message":"Deleted successfully"
  }


