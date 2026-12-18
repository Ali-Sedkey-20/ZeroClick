from fastapi import FastAPI, HTTPException, Header

app = FastAPI()

STUDENTS = {
    1: {"id": 1, "name": "Ali", "tenant": "A", "gpa": 3.2},
    2: {"id": 2, "name": "Mona", "tenant": "A", "gpa": 3.6},
    3: {"id": 3, "name": "Omar", "tenant": "B", "gpa": 2.9},
    4: {"id": 4, "name": "Sara", "tenant": "B", "gpa": 3.8},
}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/students")
def list_students(
    x_tenant: str = Header(default="A"),
    x_role: str = Header(default="student"),
):
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="forbidden")
    return [s for s in STUDENTS.values() if s["tenant"] == x_tenant]

@app.get("/students/{student_id}")
def student(
    student_id: int,
    x_tenant: str = Header(default="A"),
    x_role: str = Header(default="student"),
    x_user_id: int = Header(default=0),
):
    s = STUDENTS.get(student_id)
    if not s:
        raise HTTPException(status_code=404, detail="not found")
    if x_role == "student" and student_id != x_user_id:
        raise HTTPException(status_code=403, detail="forbidden")
    if x_role in ("staff", "admin") and s["tenant"] != x_tenant:
        raise HTTPException(status_code=403, detail="forbidden")
    return s

@app.get("/students/{student_id}/grades")
def grades(
    student_id: int,
    x_tenant: str = Header(default="A"),
    x_role: str = Header(default="student"),
    x_user_id: int = Header(default=0),
):
    s = STUDENTS.get(student_id)
    if not s:
        raise HTTPException(status_code=404, detail="not found")
    if x_role == "student" and student_id != x_user_id:
        raise HTTPException(status_code=403, detail="forbidden")
    if x_role in ("staff", "admin") and s["tenant"] != x_tenant:
        raise HTTPException(status_code=403, detail="forbidden")
    return {"student_id": student_id, "tenant": s["tenant"], "grades": [90, 85, 77]}