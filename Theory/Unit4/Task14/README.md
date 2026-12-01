# Task 14 – FastAPI Application with Docker

## Objective

To containerize a FastAPI application using Docker and execute it inside an isolated container.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Docker

## Implementation

A FastAPI application was developed with three API endpoints. A Dockerfile was created to define the application environment, install dependencies and execute the application inside a Docker container.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| GET | /students | Retrieve student records |
| GET | /health | Application health status |

## How to Run

### Build Docker Image

```bash
docker build -t fastapi-task14 .
```

### Run Docker Container

```bash
docker run -d --name task14-container -p 127.0.0.1:8000:8000 fastapi-task14
```

### Verify Container

```bash
docker ps
```

Application URL: http://127.0.0.1:8000/

Swagger UI: http://127.0.0.1:8000/docs

## Screenshots

### Docker Image

![Docker Image](Screenshots/01_docker_image.png)

### Running Container

![Running Container](Screenshots/02_running_container.png)

### Home Page

![Home Page](Screenshots/03_home.png)

### Student Records

![Student Records](Screenshots/04_students.png)

### Swagger UI

![Swagger UI](Screenshots/05_swagger_ui.png)

## Result

Successfully built a Docker image and executed a FastAPI application inside a Docker container. The API endpoints were tested through the browser.