# Task 12 – Custom Middleware in Django

## Objective

To implement custom middleware in Django for monitoring HTTP requests and responses.

## Technologies Used

- Python
- Django

## Implementation

A custom middleware was created to record HTTP request methods, request paths, response status codes and execution times. The middleware was registered in the Django settings and tested using multiple URL routes.

## URL Endpoints

| Endpoint | Description |
|---|---|
| / | Home page |
| /about/ | About page |
| /students/ | Student records |
| /invalid/ | Test 404 response |

## How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Screenshots

### Home Page

![Home Page](Screenshots/01_home.png)

### Student Records

![Student Records](Screenshots/02_students.png)

### Middleware Logs

![Middleware Logs](Screenshots/03_middleware_logs.png)

## Result

Successfully implemented custom middleware to monitor incoming HTTP requests, outgoing responses, status codes and request processing times in Django.