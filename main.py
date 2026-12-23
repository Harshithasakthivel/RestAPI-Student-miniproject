from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str

# Student data
students = [
    Student(
        student_id=101,
        name="Arun",
        department="CSE",
        year=3,
        email="arun@gmail.com"
    ),
    Student(
        student_id=102,
        name="Priya",
        department="ECE",
        year=2,
        email="priya@gmail.com"
    ),
    Student(
        student_id=103,
        name="Karthick",
        department="IT",
        year=4,
        email="karthick@gmail.com"
    )
]

# Get all students
@app.get("/students")
def get_students():
    return students