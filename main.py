from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session


app = FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    is_completed = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 

#Create API
@app.post("/todos/")
def create_todo(title: str, db: SessionLocal = Depends(get_db)):
    todo = Todo(title=title,is_completed=False)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message": "Todo created successfully",
        "data":todo 
    }

#Read all todos
@app.get("/todos/")
def read_todos(db: SessionLocal = Depends(get_db)):
    todos = db.query(Todo).all()
    return {
        "message": "Todos retrieved successfully",
        "total": len(todos),
        "data": todos
    }

#Read by Id API
@app.get("/todos/{todo_id}")
def get_todo_by_id(todo_id:int , db:SessionLocal = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        return HTTPException(status_code = 404,details = "Todo not found")
    return todo

#Update Data
@app.put("/todos/{todo_id}")
def update_data(todo_id : int,title = str ,db:SessionLocal = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        return HTTPException(status_code = 404,details = "Todo not found")
    todo.title = title
    db.commit()
    db.refresh(todo)
    return {
        "message":"Todo update successfully",
        "data": todo
    }

#delete API
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    deleted = db.query(Todo).filter(Todo.id == todo_id).delete()

    if not deleted:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.commit()
    return {"message": "Todo deleted successfully"}
