"""
1.Input của bài toán là danh sách sinh viên
2.output mong muốn là thông tin sinh viên đang học
3.điều kiện để xác định sinh viên đang học là status là active
4.các bước xử lý
tạo endpoint duyệt từng sinh viên trong danh sách students,nếu status là active thì hiển thị thông tin của sinh viên đó
còn nếu như sau khi duyệt mà không có sinh viên nào thì sẽ trả về không có sinh viên đang học data là danh sách rỗng

"""
students = [
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
from fastapi import FastAPI
app = FastAPI()
@app.get('/students/active')
def show_student_active():
    result = []
    for i in students:
        if i['status'] == 'active':
            result.append(i)
    if result == []:
        return {'message':'Không có sinh viên đang học','data':[]}
    return {'message':'Danh sách sinh viên đang học','data':result}