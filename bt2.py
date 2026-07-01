from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(
    title="Student Management API",
    description="API quản lý học viên",
    version="1.0.0"
)

# =========================
# Model
# =========================
class Student(BaseModel):
    code: str
    name: str
    email: str
    age: int = Field(..., ge=1, le=100)


# =========================
# Mock Database
# =========================
students = [
    {
        "id": 1,
        "code": "SV001",
        "name": "Nguyen Van A",
        "email": "a@gmail.com",
        "age": 20
    },
    {
        "id": 2,
        "code": "SV002",
        "name": "Tran Thi B",
        "email": "b@gmail.com",
        "age": 22
    },
    {
        "id": 3,
        "code": "SV003",
        "name": "Le Van C",
        "email": "c@gmail.com",
        "age": 18
    }
]


# =========================
# CREATE
# =========================
@app.post("/students")
def create_student(student: Student):
    new_id = max([s["id"] for s in students], default=0) + 1

    new_student = {
        "id": new_id,
        **student.model_dump()
    }

    students.append(new_student)

    return {
        "message": "Thêm học viên thành công",
        "data": new_student
    }


# =========================
# READ ALL + SEARCH/FILTER
# =========================
@app.get("/students")
def get_students(
    keyword: Optional[str] = Query(None),
    min_age: Optional[int] = Query(None, ge=1),
    max_age: Optional[int] = Query(None, le=100)
):
    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            s for s in result
            if keyword in s["name"].lower()
            or keyword in s["code"].lower()
            or keyword in s["email"].lower()
        ]

    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]

    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]

    return {
        "total": len(result),
        "data": result
    }


# =========================
# READ ONE
# =========================
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )


# =========================
# UPDATE
# =========================
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    for index, item in enumerate(students):
        if item["id"] == student_id:
            updated_student = {
                "id": student_id,
                **student.model_dump()
            }

            students[index] = updated_student

            return {
                "message": "Cập nhật thành công",
                "data": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )


# =========================
# DELETE
# =========================
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            deleted = students.pop(index)

            return {
                "message": "Xóa thành công",
                "data": deleted
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )