from fastapi import FastAPI
from typing import Optional

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def search_courses(mode: str = None, category: str = None):
    result = courses
    
    if mode is not None:
        result = [c for c in result if c["mode"] == mode]
        
    if category is not None:
        result = [c for c in result if c["category"] == category]
        
    return {
        "message": "Lọc danh sách khóa học thành công",
        "data": result
    }


@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    found_courses = [c for c in courses if c["id"] == course_id]
    if len(found_courses) > 0:
        return {
            "message": "Tìm thấy khóa học",
            "data": found_courses[0]
        }
    return {
        "message": "Không tìm thấy khóa học"
    }