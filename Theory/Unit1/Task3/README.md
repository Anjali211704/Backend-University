# Task 3 – RESTful APIs Using FastAPI

## Aim

To develop a RESTful Course Management API using FastAPI and implement CRUD operations, data validation, filtering and automatic API documentation.

## Concepts Covered

- RESTful API architecture
- HTTP methods and status codes
- CRUD operations
- Path and query parameters
- Pydantic data validation
- JSON responses
- Exception handling
- Swagger UI and ReDoc documentation

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| Pydantic | Request data validation |
| Swagger UI | Interactive API testing |
| ReDoc | API documentation |

## Project Structure

```text
Task3/
├── Screenshots/
│   ├── swagger-ui.png
│   ├── get-courses.png
│   ├── post-course.png
│   ├── put-course.png
│   ├── delete-course.png
│   └── redoc.png
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn app:app --reload --port 8001
```

Server URL: http://127.0.0.1:8001

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Displays a welcome message |
| GET | /courses | Retrieves all courses |
| GET | /courses/{course_id} | Retrieves a specific course |
| POST | /courses | Creates a new course |
| PUT | /courses/{course_id} | Updates an existing course |
| DELETE | /courses/{course_id} | Deletes a course |
| GET | /courses?department=CSE | Filters courses by department |

## Working of the Application

The application manages course records containing an ID, title, credits and department. Course data is stored in a Python list.

Pydantic models validate incoming request data. FastAPI processes requests according to their HTTP methods and returns appropriate JSON responses and status codes.

The application also supports department-based filtering using query parameters. An HTTP 404 response is returned when the requested course does not exist.

## HTTP Status Codes

| Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 204 | Resource deleted successfully |
| 404 | Resource not found |
| 422 | Request validation error |

## API Documentation

FastAPI automatically generates API documentation at:

- Swagger UI: http://127.0.0.1:8001/docs
- ReDoc: http://127.0.0.1:8001/redoc

## Output Screenshots

### Swagger UI

![Swagger UI](Screenshots/swagger-ui.png)

### GET – Retrieve Courses

![GET Request](Screenshots/get-courses.png)

### POST – Create Course

![POST Request](Screenshots/post-course.png)

### PUT – Update Course

![PUT Request](Screenshots/put-course.png)

### DELETE – Remove Course

![DELETE Request](Screenshots/delete-course.png)

### ReDoc Documentation

![ReDoc](Screenshots/redoc.png)

## Learning Outcome

This task demonstrates the development of RESTful APIs, implementation of CRUD operations, request validation, resource filtering and the use of automatically generated API documentation.

## Conclusion

A Course Management API was developed using FastAPI to demonstrate REST architecture, HTTP methods and backend data management.