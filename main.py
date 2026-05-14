from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    title: str
    done: bool = False

@app.get('/')
def root():
    return {"message": "Todo API running"}

@app.get('/todos')
def get_todos():
    return todos

@app.post('/todos')
def create_todo(items: dict):
    todos.append(items)
    return {'create': items}
