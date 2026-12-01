# Task 9 – FastAPI with Pydantic Data Validation

## Objective

To implement automatic data validation in a REST API using FastAPI and Pydantic.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- Swagger UI

## Implementation

A Student model was created using Pydantic to validate the student's name, age, email, course and marks. The API accepts valid data and automatically rejects invalid data with appropriate validation errors.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API home page |
| POST | /students | Validate student data |

## How to Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

## Screenshots

### API Home Page

![Home Page](Screenshots/01_home.png)

### Successful Data Validation

![Valid Data](Screenshots/02_valid_data.png)

### Invalid Data Validation

![Invalid Data](Screenshots/03_invalid_data.png)

## Result

Successfully implemented automatic student data validation using FastAPI and Pydantic. Valid data was accepted, while invalid data was rejected with appropriate error messages.