
import os
import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Docker Compose Student API")

DATABASE_URL = os.environ["DATABASE_URL"]


class Student(BaseModel):
    name: str
    course: str


def get_connection():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    )


def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                course VARCHAR(100)
            )
        """)


@app.get("/")
def home():
    return {
        "message": "FastAPI and PostgreSQL are running using Docker Compose"
    }


@app.get("/health")
def health():
    with get_connection() as conn:
        conn.execute("SELECT 1")

    return {"database": "Connected successfully"}


@app.post("/students", status_code=201)
def add_student(student: Student):
    create_table()

    with get_connection() as conn:
        result = conn.execute(
            """
            INSERT INTO students (name, course)
            VALUES (%s, %s)
            RETURNING id, name, course
            """,
            (student.name, student.course)
        ).fetchone()

    return {
        "message": "Student added successfully",
        "student": result
    }


@app.get("/students")
def get_students():
    create_table()

    with get_connection() as conn:
        students = conn.execute(
            "SELECT * FROM students ORDER BY id"
        ).fetchall()

    return students
