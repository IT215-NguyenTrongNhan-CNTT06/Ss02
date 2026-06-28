from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

# Dữ liệu mẫu
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students() -> Dict[str, any]:
    """
    API lấy danh sách sinh viên đang học (status = "active")
    
    Returns:
        Dict: Chứa message và danh sách sinh viên active
    """
    # Bước 1: Lọc sinh viên có status = "active"
    active_students = [student for student in students if student["status"] == "active"]
    
    # Bước 2: Xây dựng response dựa trên kết quả lọc
    if active_students:
        return {
            "message": "Danh sách sinh viên đang học",
            "data": active_students
        }
    else:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }