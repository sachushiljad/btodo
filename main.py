from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from tortoise.contrib.fastapi import register_tortoise
from models import Todo
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Enable frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/todos")
async def get_todos():
    return await Todo.all()

@app.post("/todos")
async def create_todo(todo: dict):
    return await Todo.create(**todo)

@app.put("/todos/{todo_id}")
async def update_todo(todo_id: int, todo: dict):
    todo_obj = await Todo.get(id=todo_id)
    await todo_obj.update_from_dict(todo)
    await todo_obj.save()
    return todo_obj

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    todo = await Todo.get(id=todo_id)
    await todo.delete()
    return {"deleted": True}

register_tortoise(
    app,
    db_url=os.getenv("DATABASE_URL"),
    modules={"models": ["models"]},
    generate_schemas=True,
    add_exception_handlers=True,
)
