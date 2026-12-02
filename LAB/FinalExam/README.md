# Final Examination – Containerized Django Task Tracker

## Objective

To containerize an existing Django To-Do application using Docker and demonstrate persistent data storage through local volume mapping.

## Application Description

This project extends the Django Task Tracker developed in Experiment 15. The application allows users to create, view, edit, complete and delete tasks. It includes reusable Django templates, responsive CSS, JavaScript and SQLite database storage.

The application has been packaged into a Docker image and configured to preserve its database outside the container.

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript
- Docker
- Docker Desktop

## Features

- Create and view tasks.
- Edit task titles.
- Mark tasks complete or incomplete.
- Delete tasks with confirmation.
- Responsive user interface.
- Persistent SQLite database.
- Docker containerization.
- Host port mapping and local directory mounting.

## Project Structure

```text
FinalExam/
├── todo/
├── todo_project/
├── docker-data/
│   └── db.sqlite3
├── Screenshots/
├── manage.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Local Setup

Run the following commands in Windows PowerShell from the FinalExam folder.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
New-Item -ItemType Directory -Force docker-data
python manage.py migrate
python manage.py runserver
```

Local application URL: http://127.0.0.1:8000/

## Docker Image Build

```powershell
docker build -t todo-app:v1 .
```

Verify the image:

```powershell
docker images
```

## Run Docker Container

```powershell
docker run -d --name final-todo -p 127.0.0.1:8080:8000 -v "${PWD}/docker-data:/app/data" todo-app:v1
```

Docker application URL: http://localhost:8080/

## Port Mapping

Port 8080 on the host system is mapped to port 8000 inside the Docker container. Django listens on 0.0.0.0:8000 inside the container.

## Volume Mapping

The local docker-data directory is mounted to /app/data inside the container.

The SQLite database is stored at /app/data/db.sqlite3 inside the container and docker-data/db.sqlite3 on the host system.

This allows the database to remain available even when the container is stopped, removed and recreated.

## Data Persistence Test

1. Start the Docker container.
2. Add tasks through the application.
3. Edit and complete a task.
4. Stop and remove the container.

```powershell
docker stop final-todo
docker rm final-todo
```

5. Recreate the container using the same mounted directory.

```powershell
docker run -d --name final-todo -p 127.0.0.1:8080:8000 -v "${PWD}/docker-data:/app/data" todo-app:v1
```

6. Open http://localhost:8080/ and verify that the previously created records and completion statuses are preserved.

## Useful Docker Commands

| Command | Purpose |
|---|---|
| docker build -t todo-app:v1 . | Build Docker image |
| docker images | List Docker images |
| docker run | Create and run a container |
| docker ps | List running containers |
| docker logs final-todo | Display application logs |
| docker exec final-todo ls -l /app/data | Inspect persistent database |
| docker stop final-todo | Stop the container |
| docker rm final-todo | Remove the container |

## Screenshots

### 1. Docker Image Build

![Docker Image](Screenshots/01_docker_image_build.png)

### 2. Running Container

![Running Container](Screenshots/02_running_container.png)

### 3. Container Logs

![Container Logs](Screenshots/03_container_logs.png)

### 4. Application Running

![Application](Screenshots/04_application_running.png)

### 5. CRUD Operations

![CRUD Operations](Screenshots/05_crud_operations.png)

### 6. Persistent Database

![Persistent Database](Screenshots/06_persistent_database.png)

### 7. Container Removal

![Container Removed](Screenshots/07_container_removed.png)

### 8. Container Recreation

![Container Recreated](Screenshots/08_container_recreated.png)

### 9. Data Persistence Verification

![Data Persistence](Screenshots/09_data_persistence_verified.png)

## Result

Successfully containerized the existing Django Task Tracker using Docker. The application was accessed through a mapped host port, and SQLite data was preserved after stopping, removing and recreating the container using the same local directory.

## Related Project

[Experiment 15 – Django To-Do Application](../Exp15/)

[Main Repository](../../README.md)

[Published Project Portfolio](https://anjali211704.github.io/Backend-University/)