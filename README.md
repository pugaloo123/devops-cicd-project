# DevOps CI/CD Project

FastAPI Todo API with fully automated CI/CD pipeline.

![CI Pipeline](https://github.com/pugaloo123/devops-cicd-project/actions/workflows/ci.yml/badge.svg)

## 🏗️ Architecture
GitHub Push → GitHub Actions → Tests → Docker Build → Render.com

## 🛠️ Tech Stack

- **FastAPI** — REST API
- **Docker** — containerization
- **GitHub Actions** — CI/CD pipeline
- **Render.com** — cloud deployment

## 🚀 Quick Start

Clone and run locally:

```bash
git clone https://github.com/pugaloo123/devops-cicd-project/
cd devops-cicd-project
pip install -r requirements.txt
uvicorn main:app --reload
```

Or with Docker:

```bash
docker build -t devops-cicd-project:v1 .
docker run -p 8000:8000 devops-cicd-project:v1
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/todos` | Get all todos |
| POST | `/todos` | Create a todo |

## 🔗 Live Demo

[https://devops-cicd-project-ww0v.onrender.com](https://devops-cicd-project-ww0v.onrender.com)

## ✅ Running Tests

```bash
pytest -v
```