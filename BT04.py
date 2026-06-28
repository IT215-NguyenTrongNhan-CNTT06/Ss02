from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

# Dữ liệu mẫu với các trường hợp đặc biệt
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},  # Thiếu quantity - sẽ bị bỏ qua
    {"id": 7, "title": "Spring Boot", "quantity": -2}  # Quantity âm - sẽ bị bỏ qua
]

@app.get("/books/low-stock")
def get_low_stock_books() -> Dict[str, any]:
    """
    API lấy danh sách sách sắp hết hàng (quantity <= 5)
    
    Xử lý các trường hợp đặc biệt:
    - Bỏ qua sách thiếu trường quantity
    - Bỏ qua sách có quantity < 0
    
    Returns:
        Dict: {
            "message": str,
            "data": List[Dict]
        }
    """
    # Sử dụng list comprehension để lọc sách
    # - Kiểm tra có trường "quantity"
    # - Kiểm tra quantity >= 0
    # - Kiểm tra quantity <= 5
    low_stock_books = [
        book for book in books
        if "quantity" in book 
        and book["quantity"] >= 0 
        and book["quantity"] <= 5
    ]
    
    # Xây dựng response dựa trên kết quả
    if low_stock_books:
        return {
            "message": "Danh sách sách sắp hết hàng",
            "data": low_stock_books
        }
    else:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }