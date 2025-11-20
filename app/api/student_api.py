# app/api/student_api.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud_student
from app.models.schemas import StudentCreate, StudentRead, StudentUpdate

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/", response_model=list[StudentRead])
def get_students(db: Session = Depends(get_db)):
    return crud_student.get_all_students(db)

@router.get("/{telegram_id}", response_model=StudentRead)
def get_student_by_id(telegram_id: int, db: Session = Depends(get_db)):
    student = crud_student.get_student_by_telegram_id(db, telegram_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

@router.post("/", response_model=StudentRead)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing = crud_student.get_student_by_telegram_id(db, student.telegram_id)
    if existing:
        raise HTTPException(status_code=400, detail="Student already exists")
    return crud_student.create_student(db, student)

@router.delete("/delete/{telegram_id}")
def delete_student(telegram_id: int, db: Session = Depends(get_db)):
    result = crud_student.delete_student_by_telegram_id(db, telegram_id)
    if not result:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"status": "deleted"}

@router.put("/update/{telegram_id}", response_model=StudentRead)
def update_student_route(telegram_id: int, data: StudentUpdate, db: Session = Depends(get_db)):
    updated = crud_student.update_student(db, telegram_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated
