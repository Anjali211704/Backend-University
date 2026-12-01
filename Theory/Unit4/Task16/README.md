# Task 16 – GitHub Actions and CI/CD Pipeline

## Objective

To implement an automated CI/CD pipeline using GitHub Actions for a FastAPI application.

## Technologies Used

- Python
- FastAPI
- Pytest
- GitHub Actions
- YAML

## Implementation

A FastAPI application was created with three API endpoints. Automated tests were implemented using Pytest. A GitHub Actions workflow was configured to install dependencies, execute tests, build an application package and upload it as an artifact whenever relevant code changes are pushed to GitHub.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| GET | /health | Application health status |
| GET | /add/a/b | Addition of two numbers |

## How to Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Run Tests

```bash
python -m pytest -v
```

## Workflow Location

`.github/workflows/task16.yml`

## Screenshots

### Local Testing

![Local Testing](Screenshots/01_local_testing.png)

### Swagger UI

![Swagger UI](Screenshots/02_swagger_ui.png)

### GitHub Actions

![GitHub Actions](Screenshots/03_github_actions.png)

### Successful Pipeline

![Pipeline Success](Screenshots/04_pipeline_success.png)

### Application Artifact

![Application Artifact](Screenshots/05_application_artifact.png)

## Result

Successfully implemented an automated pipeline using GitHub Actions. All automated tests passed, and the application package was generated successfully.