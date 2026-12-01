# Task 7 – Data Modeling Using SQLAlchemy ORM and SQLite

## Aim

To implement relational database models using SQLAlchemy ORM and SQLite and perform CRUD operations with database relationships.

## Concepts Covered

- Object Relational Mapping (ORM)
- Relational database modeling
- Primary and foreign keys
- Composite primary keys
- One-to-many relationships
- Many-to-many relationships
- Database constraints
- CRUD operations
- Cascade deletion

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application programming |
| SQLAlchemy | Object Relational Mapping |
| SQLite | Local relational database |

## Project Structure

```text
Task7/
├── Screenshots/
│   └── orm-crud-output.png
├── app.py
├── requirements.txt
└── README.md
```

The students.db database file is generated automatically during execution.

## Installation and Execution

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Execute the application:

```bash
python app.py
```

## Database Models

| Model | Description |
|---|---|
| Department | Stores department information |
| Student | Stores student details |
| Faculty | Stores faculty information |
| Course | Stores course details and credits |
| Enrollment | Connects students with courses |

## Database Relationships

- One department can have multiple students.
- One department can have multiple faculty members.
- One department can offer multiple courses.
- One faculty member can teach multiple courses.
- Students and courses have a many-to-many relationship through the Enrollment model.

## CRUD Operations

| Operation | Implementation |
|---|---|
| Create | Adds a student and course enrollment |
| Read | Retrieves students belonging to the CSE branch |
| Update | Updates the student's branch and department |
| Delete | Removes the student and associated enrollment |

## Cascade Deletion

SQLAlchemy cascade deletion removes the associated enrollment records when a student is deleted through the ORM.

## Output Screenshot

![ORM CRUD Operations](Screenshots/orm-crud-output.png)

## Learning Outcome

This task demonstrates database modeling, relational mappings and CRUD operations using Python objects through SQLAlchemy ORM.

## Conclusion

A student management database was implemented using SQLAlchemy and SQLite to demonstrate relational database design, data manipulation and relationship management.