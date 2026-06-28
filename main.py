from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI(
    title = "API Quản lý sinh viên",
    description = "Đây là quản lý cá biệt",
    version = "1.0.0"
)

class Student(BaseModel):
    email: str
    password: str
    age: int

student_database = {
    1 : {"email": "khoa@gmail.com" ,"password":"123", "age": 67}

}

@app.post("/students",tags = ["Students"], summary = "thêm sinh viên" )
def create_student(student:Student):
    student_id = len(student_database) + 1 
    new_student ={
        "email": student.email,
        "password": student.password,
        "age": student.age,
    }
    student_database[student_id] = new_student
    return new_student


@app.get("/students",tags = ["Students"])
def get_all_students():
    return list(student_database)

# Tao Api 
@app.get("/")
def  get_root():
    return {"message": "Lấy dữ liệu thành công"}