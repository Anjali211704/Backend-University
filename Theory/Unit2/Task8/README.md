# Task 8 – Database Relationships using SQLAlchemy

## Objective

To implement a one-to-many relationship between departments and students using SQLAlchemy ORM.

## Technologies Used

- Python
- SQLAlchemy
- SQLite

## Implementation

Two database tables, Department and Student, were created. A foreign key was used to establish a relationship between them. Each department can have multiple students, while each student belongs to one department.

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

## Screenshots

### Database Relationship Output
### Database Creation
![Relationship Output and DataBase Creation](screenshots/relationship_output and database_creation)

## Result

Successfully implemented a one-to-many database relationship and retrieved related records using SQLAlchemy ORM.