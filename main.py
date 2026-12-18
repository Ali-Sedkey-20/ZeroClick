from fastapi import FastAPI,HTTPException,Header

app= FastAPI()

STUDENTS = {
    1: {"id": 1, "name": "Ali", "tenant": "A", "gpa": 3.2},
    2: {"id": 2, "name": "Mona", "tenant": "A", "gpa": 3.6},
    3: {"id": 3, "name": "Omar", "tenant": "B", "gpa": 2.9},
    4: {"id": 4, "name": "Sara", "tenant": "B", "gpa": 3.8},
}

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/students/{student_id}")
def student(student_id: int, x_tenant: str = Header(default="A")):
    s = STUDENTS.get(student_id)
    if not s:
        raise HTTPException(status_code=404,detail="not found")
    if s ["tenant"]!=x_tenant:
        raise HTTPException(status_code=403 ,detail="forbidden")
    return s 

@app.get("/students/{student_id}/grades")
def grades(student_id: int, x_tenant: str = Header(default="A")):
    s = STUDENTS.get(student_id)
    if not s:
        raise HTTPException(status_code=404, detail="not found")
    if s ["tenant"] != x_tenant:
        raise HTTPException(status_code=403, detail="forbidden")
    return {"student_id":student_id,"tenant":s["tenant"],"grades":[90,85,77]}