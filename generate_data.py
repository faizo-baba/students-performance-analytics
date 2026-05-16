import random
from faker import Faker
import mysql.connector

fake = Faker()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@khan100",
    database="students_performance_analytics"
)

cursor = conn.cursor()

departments = ["Software Engineering", "Computer Science", "Data Science"]

for dept in departments:
    cursor.execute("INSERT INTO departments (department_name) VALUES (%s)", (dept,))

courses = [
    ("SE201", "Database Systems", 3, 1),
    ("SE301", "Data Structures", 3, 1),
    ("CS101", "Programming Fundamentals", 3, 2),
    ("DS201", "Statistics", 3, 3),
    ("DS301", "Machine Learning", 3, 3)
]

for course in courses:
    cursor.execute("""
        INSERT INTO courses (course_code, course_name, credit_hours, department_id)
        VALUES (%s, %s, %s, %s)
    """, course)

for _ in range(8):
    cursor.execute("""
        INSERT INTO teachers (first_name, last_name, email, department_id, hire_date)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        fake.first_name(),
        fake.last_name(),
        fake.email(),
        random.randint(1, 3),
        fake.date_between(start_date='-5y', end_date='today')
    ))

for i in range(1, 201):
    cursor.execute("""
        INSERT INTO students 
        (roll_no, first_name, last_name, gender, date_of_birth, email, department_id, enrollment_year)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        f"SE{i:03}",
        fake.first_name(),
        fake.last_name(),
        random.choice(["Male", "Female"]),
        fake.date_of_birth(minimum_age=18, maximum_age=25),
        fake.email(),
        random.randint(1, 3),
        random.randint(2022, 2024)
    ))

semesters = [
    ("Fall", 2024),
    ("Spring", 2025)
]

for sem in semesters:
    cursor.execute("""
        INSERT INTO semesters (semester_name, year)
        VALUES (%s, %s)
    """, sem)

for _ in range(1500):
    marks = random.randint(40, 100)

    if marks >= 85:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 55:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "F"

    cursor.execute("""
        INSERT INTO enrollments
        (student_id, course_id, teacher_id, semester_id, marks, grade)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        random.randint(1, 200),
        random.randint(1, 5),
        random.randint(1, 8),
        random.randint(1, 2),
        marks,
        grade
    ))

conn.commit()
cursor.close()
conn.close()

print("✅ Data Generated Successfully!")