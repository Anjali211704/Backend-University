
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    now = datetime.now().strftime(
        "%d %B %Y, %I:%M:%S %p"
    )

    student = {
        "name": "Anjali",
        "branch": "CSE",
        "semester": 5
    }

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "title": "FastAPI and Jinja2",
            "student": student,
            "now": now
        }
    )
