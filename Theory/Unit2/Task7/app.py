
from pathlib import Path
from datetime import date
from sqlalchemy import (
    create_engine, Column, Integer, String, Date,
    ForeignKey, CheckConstraint, select
)
from sqlalchemy.orm import declarative_base, relationship, Session

Base = declarative_base()

db_path = Path(__file__).with_name("students.db")
engine = create_engine(f"sqlite:///{db_path.as_posix()}")


# Department Model
class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)

    students = relationship(
        "Student", back_populates="department"
    )


# Student Model
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    branch = Column(String(50), nullable=False)
    enrollment_date = Column(Date, default=date.today, nullable=False)

    department_id = Column(
        Integer, ForeignKey("departments.id"), nullable=False
    )

    department = relationship(
        "Department", back_populates="students"
    )

    enrollments = relationship(
        "Enrollment",
        back_populates="student",
        cascade="all, delete-orphan"
    )


# Faculty Model
class Faculty(Base):
    __tablename__ = "faculty"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    department_id = Column(
        Integer, ForeignKey("departments.id"), nullable=False
    )

    department = relationship("Department")


# Course Model
class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    credits = Column(Integer, nullable=False)

    department_id = Column(
        Integer, ForeignKey("departments.id"), nullable=False
    )

    faculty_id = Column(
        Integer, ForeignKey("faculty.id"), nullable=False
    )

    department = relationship("Department")
    faculty = relationship("Faculty")

    __table_args__ = (
        CheckConstraint("credits BETWEEN 1 AND 6"),
    )


# Enrollment Model
class Enrollment(Base):
    __tablename__ = "enrollments"

    student_id = Column(
        Integer, ForeignKey("students.id"), primary_key=True
    )

    course_id = Column(
        Integer, ForeignKey("courses.id"), primary_key=True
    )

    semester = Column(Integer, nullable=False)
    grade = Column(String(2))

    student = relationship(
        "Student", back_populates="enrollments"
    )

    course = relationship("Course")


# Create database tables
Base.metadata.create_all(engine)


with Session(engine) as session:

    # Insert initial records only on the first run
    if session.scalar(select(Department).limit(1)) is None:

        cse = Department(name="CSE")
        ece = Department(name="ECE")

        teacher = Faculty(
            name="Demo Faculty",
            department=cse
        )

        course = Course(
            title="Backend Development",
            credits=4,
            department=cse,
            faculty=teacher
        )

        student = Student(
            name="Anjali",
            email="anjali@example.com",
            branch="CSE",
            department=cse
        )

        student.enrollments.append(
            Enrollment(course=course, semester=5, grade="A")
        )

        session.add_all([student, ece])
        session.commit()

    cse = session.scalar(
        select(Department).where(Department.name == "CSE")
    )

    ece = session.scalar(
        select(Department).where(Department.name == "ECE")
    )

    course = session.scalar(
        select(Course).where(
            Course.title == "Backend Development"
        )
    )

    # CREATE
    print("=== CREATE ===")

    new_student = Student(
        name="Aarav",
        email="aarav@example.com",
        branch="CSE",
        department=cse
    )

    new_student.enrollments.append(
        Enrollment(course=course, semester=5, grade="B")
    )

    session.add(new_student)
    session.flush()

    print(f"Added: {new_student.name} | {new_student.branch}")


    # READ
    print("\n=== READ: CSE STUDENTS ===")

    students = session.scalars(
        select(Student).where(Student.branch == "CSE")
    )

    for student in students:
        print(f"{student.name} | {student.branch}")

        for enrollment in student.enrollments:
            print(
                f"  Course: {enrollment.course.title}"
                f" | Grade: {enrollment.grade}"
            )


    # UPDATE
    print("\n=== UPDATE ===")

    new_student.branch = "ECE"
    new_student.department = ece

    session.flush()

    print(f"Updated: {new_student.name} | {new_student.branch}")


    # DELETE AND CASCADE
    print("\n=== DELETE AND CASCADE ===")

    student_id = new_student.id

    session.delete(new_student)
    session.flush()

    remaining = session.scalars(
        select(Enrollment).where(
            Enrollment.student_id == student_id
        )
    ).all()

    print(f"Student deleted: {session.get(Student, student_id) is None}")
    print(f"Remaining enrollments: {len(remaining)}")

    session.commit()

    print("\nDatabase saved successfully: students.db")
