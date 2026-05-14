from turtle import reset
from urllib import response

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get('/')
    assert response.status_code == 200
    assert response.json() == {"message": "Todo API running"}

def test_get_todos():
    response = client.get('/todos')
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_todo():
    response = client.post('/todos', json={"title": "test todo", "done": False})
    assert response.status_code == 200
    assert response.json()["create"]["title"] == "test todo"