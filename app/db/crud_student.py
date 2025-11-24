from typing import Optional, List

from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.students import Student
from app.models.subjects import Subject
from app.models.schemas import StudentCreate, StudentUpdate


def get_all_students(db: Session) -> List[Student]:
    return db.query(Student).all()


def get_student_by_telegram_id(db: Session, telegram_id: int) -> Optional[Student]:
    return db.query(Student).filter(Student.telegram_id == telegram_id).first()


def validate_subject_ids(db: Session, subject_ids: list[int]):
    if not subject_ids:
        return []

    subjects = db.query(Subject).filter(Subject.id.in_(subject_ids)).all()

    if len(subjects) != len(subject_ids):
        raise HTTPException(
            status_code=400,
            detail="Некоторые предметы не существуют. Проверьте subject_ids."
        )

    return subjects


def create_student(db: Session, data: StudentCreate):
    student = Student(
        telegram_id=data.telegram_id,
        username=data.username,
        age=data.age,
        bio=data.bio,
        photo_url=data.photo_url,
    )

    subjects = validate_subject_ids(db, data.subject_ids)
    student.subjects = subjects

    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def update_student(db: Session, telegram_id: int, data: StudentUpdate):
    student = db.query(Student).filter(Student.telegram_id == telegram_id).first()
    if not student:
        return None

    update_data = data.dict(exclude_unset=True)

    for k, v in update_data.items():
        if k != "subject_ids":
            setattr(student, k, v)

    if data.subject_ids is not None:
        subjects = validate_subject_ids(db, data.subject_ids)
        student.subjects = subjects

    db.commit()
    db.refresh(student)
    return student


def delete_student_by_telegram_id(db: Session, telegram_id: int) -> bool | None:
    student = db.query(Student).filter(Student.telegram_id == telegram_id).first()

    if not student:
        return None

    db.delete(student)
    db.commit()
    return True
