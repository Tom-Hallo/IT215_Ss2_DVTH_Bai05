from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Bình"},
    {"id": 3, "name": "Cường"}
]


@app.get("/students")
def get_students():
    return students


@app.get("/students/detail")
def get_student_detail():
    return students[0]


@app.post("/students")
def add_student():
    return {"message": "Đã thực hiện thêm sinh viên."}


@app.put("/students/update")
def update_student():
    return {"message": "Đã thực hiện cập nhật sinh viên."}


@app.delete("/students/delete")
def delete_student():
    return {"message": "Đã thực hiện xóa sinh viên."}


@app.get("/students/statistics")
def statistics():
    return {"message": "Có 3 sinh viên trong hệ thống."}


@app.get("/students/top")
def top_students():
    return {"message": "Đây là danh sách sinh viên xuất sắc."}


@app.get("/students/new")
def new_students():
    return {"message": "Đây là danh sách sinh viên mới."}