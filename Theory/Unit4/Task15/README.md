# Task 15 – Docker Compose with FastAPI and PostgreSQL

## Objective

To implement a multi-container application using Docker Compose with FastAPI and PostgreSQL.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- Docker
- Docker Compose
- Psycopg

## Implementation

Two Docker containers were configured using Docker Compose. The FastAPI container handles HTTP requests, while the PostgreSQL container stores student records. Both containers communicate through a shared Docker network. A Docker volume was used for persistent database storage.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| GET | /health | Database connection status |
| POST | /students | Add student records |
| GET | /students | Retrieve student records |

## How to Run

```bash
docker compose up --build -d
```

## Verify Running Containers

```bash
docker compose ps
```

## Verify Database Records

```bash
docker compose exec db psql -U student -d college -c "SELECT * FROM students;"
```

Swagger UI: http://127.0.0.1:8000/docs

## Screenshots

### Docker Compose

![Docker Compose](Screenshots/01_docker_compose.png)

### Running Containers

![Docker Desktop](Screenshots/02_docker_desktop.png)

### Database Connection

![Database Connection](Screenshots/03_database_connection.png)

### Create Student

![Create Student](Screenshots/04_create_student.png)

### Student Records

![Student Records](Screenshots/05_student_records.png)

### PostgreSQL Database

![PostgreSQL Database](Screenshots/06_postgresql_database.png)

## Stop Containers

```bash
docker compose down
```

## Result

Successfully implemented a multi-container application using Docker Compose. FastAPI and PostgreSQL communicated successfully, and student records were stored and retrieved from the database.