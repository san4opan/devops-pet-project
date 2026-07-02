from fastapi import FastAPI
from pydantic import BaseModel
import asyncpg
import os

app = FastAPI()

# Берем адрес базы данных из переменных окружения (мы настроим их в Docker)
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/appdb")

class Task(BaseModel):
    title: str
    completed: bool = False

# При запуске приложения подключаемся к БД и создаем таблицу, если её нет
@app.on_event("startup")
async def startup():
    app.state.db = await asyncpg.connect(DATABASE_URL)
    await app.state.db.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            title VARCHAR(255),
            completed BOOLEAN
        )
    ''')

@app.get("/")
async def root():
    return {"message": "Привет, DevOps! Это обновленная версия от san4o!"}

@app.get("/tasks")
async def get_tasks():
    rows = await app.state.db.fetch("SELECT * FROM tasks")
    return [{"id": r["id"], "title": r["title"], "completed": r["completed"]} for r in rows]

@app.post("/tasks")
async def create_task(task: Task):
    await app.state.db.execute("INSERT INTO tasks(title, completed) VALUES($1, $2)", task.title, task.completed)
    return {"message": "Задача создана"}