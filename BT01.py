from fastapi import FastAPI
from typing import List

app = FastAPI()

students = ["An", "Binh", "Cuong"]

# Sửa 1: Đổi endpoint sang chuẩn RESTful
# Sửa 2: Trả về JSON array thay vì string
@app.get("/students")
def get_students() -> List[str]:
    return students  # FastAPI tự động chuyển thành JSON array

# Hoặc nếu muốn thêm thông tin (khuyến nghị):
@app.get("/students")
def get_students():
    return {
        "status": "success",
        "data": students,
        "total": len(students)
    }


"""
Đổi endpoint: /getStudents → /students
Trả về JSON array: Trả trực tiếp students thay vì string concat
Thêm type hint: -> List[str] để rõ ràng kiểu dữ liệu
Tuân thủ RESTful: Sử dụng danh từ, không dùng động từ trong URL
Đúng format dữ liệu: Frontend nhận được JSON array, dễ xử lý
    
"""
