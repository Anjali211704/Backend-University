
from fastapi import FastAPI

app = FastAPI(title="CI/CD Demo API")


@app.get("/")
def home():
    return {"message": "GitHub Actions CI/CD Demo"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}
