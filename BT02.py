from fastapi import FastAPI
from typing import List

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# Sửa 1: Đổi endpoint từ /student thành /students (số nhiều)
# Sửa 2: Trả về toàn bộ danh sách thay vì chỉ students[0]
# Sửa 3: Đổi tên hàm rõ nghĩa hơn
@app.get("/students")
def get_all_students() -> List[dict]:
    return students

# Bonus: API lấy sinh viên theo ID (nếu cần)
@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"error": "Student not found"}


"""
1. Endpoint hiện tại trong source code là gì?
Endpoint hiện tại là: /student
Được khai báo ở dòng 9: @app.get("/student")


2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
Vì trong source code không có route cho /students
FastAPI chỉ có route /student, nên khi gọi /students, FastAPI không tìm thấy route khớp và trả về lỗi 404
Đây là lỗi route không khớp (path mismatch)


3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
Theo chuẩn RESTful:
/student (số ít) thường dùng để lấy 1 sinh viên cụ thể
/students (số nhiều) dùng để lấy danh sách sinh viên
Yêu cầu khách hàng là lấy toàn bộ danh sách, nên phải dùng số nhiều
Tên endpoint đang không đúng ý nghĩa nghiệp vụ


4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
Dòng students[0] chỉ trả về phần tử đầu tiên của mảng (sinh viên An)
Yêu cầu là trả về toàn bộ danh sách sinh viên
Code này chỉ đúng nếu muốn lấy 1 sinh viên (ví dụ: /students/1 để lấy sinh viên có id=1)


5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
Đường dẫn đúng là: /students
Theo đúng yêu cầu của khách hàng: GET /students
"""