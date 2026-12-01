
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, Session

app = FastAPI(title="Student Management API")

# Database configuration
engine = create_engine(
    "sqlite:///students.db",
    connect_args={"check_same_thread": False}
)

Base = declarative_base()


# Database model
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    age = Column(Integer)
    course = Column(String(100))


Base.metadata.create_all(engine)


# Pydantic model
class StudentData(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=60)
    course: str


# Home page
@app.get("/")
def home():
    return {"message": "Student Management API is running"}


# CREATE
@app.post("/students", status_code=201)
def create_student(student: StudentData):
    with Session(engine) as db:
        new_student = Student(**student.model_dump())
        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return {
            "message": "Student added successfully",
            "id": new_student.id
        }


# READ all students
@app.get("/students")
def get_students():
    with Session(engine) as db:
        return db.query(Student).all()


# READ a particular student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    with Session(engine) as db:
        student = db.get(Student, student_id)

        if not student:
            raise HTTPException(404, "Student not found")

        return student


# UPDATE
@app.put("/students/{student_id}")
def update_student(student_id: int, data: StudentData):
    with Session(engine) as db:
        student = db.get(Student, student_id)

        if not student:
            raise HTTPException(404, "Student not found")

        student.name = data.name
        student.age = data.age
        student.course = data.course

        db.commit()

        return {"message": "Student updated successfully"}


# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with Session(engine) as db:
        student = db.get(Student, student_id)

        if not student:
            raise HTTPException(404, "Student not found")

        db.delete(student)
        db.commit()

        return {"message": "Student deleted successfully"}
