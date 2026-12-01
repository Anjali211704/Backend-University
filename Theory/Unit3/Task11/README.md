# Task 11 – Django REST Framework API

## Objective

To develop a REST API using Django REST Framework and perform CRUD operations on student records.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite

## Implementation

A Student model was created to store student information. Serializers were used for data conversion and validation, while ModelViewSet and routers were used to implement REST API endpoints.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/ | API root |
| GET | /api/students/ | Retrieve all students |
| POST | /api/students/ | Add a student |
| GET | /api/students/id/ | Retrieve a specific student |
| PUT | /api/students/id/ | Update student details |
| DELETE | /api/students/id/ | Delete a student |

## How to Run

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

API URL: http://127.0.0.1:8000/api/

## Screenshots

### API Root

![API Root](Screenshots/01_api_root.png)

### Create Student

![Create Student](Screenshots/02_create_student.png)

### Student List

![Student List](Screenshots/03_student_list.png)

### Update Student

![Update Student](Screenshots/04_update_student.png)

### Delete Student

![Delete Student](Screenshots/05_delete_student.png)

### Final Output

![Final Output](Screenshots/06_final_output.png)

## Result

Successfully developed a REST API using Django REST Framework and performed CRUD operations on student records stored in an SQLite database.