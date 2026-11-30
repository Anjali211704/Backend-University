
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(title="Course Management API")


class Course(BaseModel):
    title: str
    credits: int
    department: str


courses = [
    {
        "id": 1,
        "title": "Backend Development",
        "credits": 4,
        "department": "CSE"
    },
    {
        "id": 2,
        "title": "Digital Electronics",
        "credits": 3,
        "department": "ECE"
    },
    {
        "id": 3,
        "title": "Cryptography",
        "credits": 4,
        "department": "CSE"
    }
]


@app.get("/")
def home():
    return {"message": "Welcome to Course Management API"}


# Retrieve all courses and filter by department
@app.get("/courses")
def get_courses(department: str = None):
    if department:
        return [
            c for c in courses
            if c["department"].upper() == department.upper()
        ]
    return courses


# Retrieve a particular course
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(404, "Course not found")


# Create a new course
@app.post("/courses", status_code=201)
def add_course(course: Course):
    new_course = {
        "id": max((c["id"] for c in courses), default=0) + 1,
        **course.model_dump()
    }

    courses.append(new_course)
    return new_course


# Update an existing course
@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    for index, c in enumerate(courses):
        if c["id"] == course_id:
            courses[index] = {
                "id": course_id,
                **course.model_dump()
            }
            return courses[index]

    raise HTTPException(404, "Course not found")


# Delete a course
@app.delete("/courses/{course_id}", status_code=204)
def delete_course(course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            courses.pop(index)
            return Response(status_code=204)

    raise HTTPException(404, "Course not found")
