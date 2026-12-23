import os
from fastapi import FastAPI

app = FastAPI(title=os.getenv("APP_NAME", "Docker FastAPI Demo"))


@app.get("/health")
def health():
    return {
        "status": "ok",
        "app_name": os.getenv("APP_NAME", "Docker FastAPI Demo"),
        "env": os.getenv("APP_ENV", "dev"),
    }


@app.get("/items")
def get_items():
    return {
        "items": [
            {"id": 1, "name": "Docker Image"},
            {"id": 2, "name": "Docker Container"},
            {"id": 3, "name": "Port Mapping v3"},
        ]
    }
