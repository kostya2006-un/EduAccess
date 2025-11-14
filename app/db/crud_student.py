# app/db/crud_student.py
from typing import Optional, List
from sqlalchemy.orm import Session
from app.models.students import Student
from app.models.subjects import Subject
from app.models.schemas import StudentCreate

def get_all_students(db: Session) -> List[Student]:
    return db.query(Student).all()

def get_student_by_telegram_id(db: Session, telegram_id: int) -> Optional[Student]:
    return db.query(Student).filter(Student.telegram_id == telegram_id).first()

def create_student(db: Session, student: StudentCreate) -> Student:
    # создаём/подготавливаем студента
    db_student = Student(
        telegram_id=student.telegram_id,
        username=student.username
    )

    # если есть subject_ids, подгружаем соответствующие Subject объекты
    if student.subject_ids:
        subjects = db.query(Subject).filter(Subject.id.in_(student.subject_ids)).all()
        # можно валидировать: отобрать только те subject_ids, которые нашли
        db_student.subjects = subjects

    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student_by_telegram_id(db: Session, telegram_id: int) -> bool | None:
    student = get_student_by_telegram_id(db, telegram_id)

    db.delete(student)
    db.commit()
    return True
