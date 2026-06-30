from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()

students = [
    {
    "full_name": "Nguyen Van A",
    "email": "vana@gmail.com",
    "age": 20,
    "course": "python",
    "phone": "0987654321"
    }
]

class CreateStudents(BaseModel):
    full_name: str = Field(pattern='^[a-zA-Z\s]+$', min_length=3)
    email: str = Field(pattern=r'^[^\s@]+@[^\s@]+\.[^\s@]+$')
    age: int
    course: str
    phone: str
    

@app.post('/students')
def create_student(student: CreateStudents):
    for stu in students:
        if student.email == stu.get('email'): 
            return {
                    "detail": "Email đã tồn tại trong hệ thống"
                    }
            
    new_stu = {
        'full_name': student.full_name,
        'email': student.email,
        'age': student.age,
        'course': student.course,
        'phone': student.phone,
    }
    students.append(new_stu)
    return {
        'message': 'Đã thêm sinh viên thành công'
    }