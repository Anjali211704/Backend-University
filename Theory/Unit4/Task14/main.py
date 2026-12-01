
from fastapi import FastAPI

app = FastAPI(title="Docker FastAPI Application")


@app.get("/")
def home():
    return {
        "message": "FastAPI is running inside Docker!"
    }


@app.get("/students")
def students():
    return {
        "students": [
            {"id": 1, "name": "Anjali", "course": "CSE"},
            {"id": 2, "name": "Riya", "course": "IT"},
            {"id": 3, "name": "Rahul", "course": "CSE"}
        ]
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
