from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todos(BaseModel):
    id: int
    title: str
    completed: bool = False

@app.post("/todos")
async def create_todo(todo: Todos):
    todos.append(todo)
    return {"message": "Todo created successfully", "todo": todo}

@app.get("/get-todos")
async def get_todos():
    return {"todos": todos}

@app.get("/get-todo/{todo_id}")
async def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return {"todo": todo}
    return {"message": "Todo not found"}


@app.put("/update-todo/{todo_id}") 
async def update_todo(todo_id: int, updated_todo: Todos):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return {"message": "Todo updated successfully", "todo": updated_todo}
    return {"message": "Todo not found"}


@app.delete("/delete-todo/{todo_id}")
async def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            deleted_todo = todos.pop(index)
            return {"message": "Todo deleted successfully", "todo": deleted_todo}
    return {"message": "Todo not found"}