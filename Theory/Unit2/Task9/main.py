
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Student Validation API")


class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=18, le=60)
    email: EmailStr
    course: str = Field(min_length=2)
    marks: float = Field(ge=0, le=100)


@app.get("/")
def home():
    return {"message": "Student Validation API is running"}


@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student data validated successfully",
        "student": student.model_dump()
    }
