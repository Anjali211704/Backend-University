
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()


# Department table
class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))

    students = relationship("Student", back_populates="department")


# Student table
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    department_id = Column(Integer, ForeignKey("departments.id"))

    department = relationship("Department", back_populates="students")


# Create database
engine = create_engine("sqlite:///college.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


# Insert records
if session.query(Department).count() == 0:

    cse = Department(name="CSE")
    it = Department(name="IT")

    students = [
        Student(name="Anjali", department=cse),
        Student(name="Riya", department=cse),
        Student(name="Rahul", department=cse),
        Student(name="Aman", department=it),
        Student(name="Priya", department=it)
    ]

    session.add_all([cse, it] + students)
    session.commit()


# Display departments and their students
print("Database created successfully!")
print("\nDepartment and Student Relationships:")

for department in session.query(Department).all():

    print(f"\nDepartment: {department.name}")

    for student in department.students:
        print(f"  Student: {student.name}")


# Display students and their departments
print("\nStudent and Department Details:")

for student in session.query(Student).all():
    print(f"{student.name} -> {student.department.name}")

session.close()
