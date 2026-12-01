# Task 13 – Caching and Unit Testing in Django

## Objective

To implement caching and automated unit testing in a Django application.

## Technologies Used

- Python
- Django
- Django Cache Framework
- Django Testing Framework

## Implementation

Django's local memory cache was used to temporarily store student records. The first request generates the data, while subsequent requests retrieve the stored data from the cache.

Three automated tests were implemented to verify the home page, cache miss and cache hit operations.

## How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Run Unit Tests

```bash
python manage.py test demo
```

## Screenshots

### Home Page

![Home Page](Screenshots/01_home.png)

### Cache Miss

![Cache Miss](Screenshots/02_cache_miss.png)

### Cache Hit

![Cache Hit](Screenshots/03_cache_hit.png)

### Unit Testing

![Unit Testing](Screenshots/04_unit_testing.png)

## Result

Successfully implemented caching to avoid repeated data generation and automated testing to verify application functionality. All three tests passed successfully.