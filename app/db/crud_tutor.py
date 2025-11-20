# app/db/crud_tutor.py
from typing import Optional, List

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.tutors import Tutor
from app.models.subjects import Subject
from app.models.schemas import TutorCreate, TutorUpdate


def get_all_tutors(db: Session) -> List[Tutor]:
    return db.query(Tutor).all()

def get_tutor_by_telegram_id(db: Session, telegram_id: int) -> Optional[Tutor]:
    return db.query(Tutor).filter(Tutor.telegram_id == telegram_id).first()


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


def create_tutor(db: Session, data: TutorCreate):
    tutor = Tutor(
        telegram_id=data.telegram_id,
        username=data.username,
        description=data.description,
        photo_url=str(data.photo_url) if data.photo_url else None,
        price_per_lesson=data.price_per_lesson,
        lesson_duration=data.lesson_duration,
    )

    subjects = validate_subject_ids(db, data.subject_ids)
    tutor.subjects = subjects

    db.add(tutor)
    db.commit()
    db.refresh(tutor)
    return tutor


def update_tutor(db: Session, telegram_id: int, data: TutorUpdate):
    tutor = db.query(Tutor).filter(Tutor.telegram_id == telegram_id).first()
    if not tutor:
        return None

    update_data = data.dict(exclude_unset=True)

    for field, value in update_data.items():
        if field == "subject_ids":
            continue

        if field == "photo_url" and value is not None:
            value = str(value)  # <<< FIX

        setattr(tutor, field, value)

    if data.subject_ids is not None:
        subjects = validate_subject_ids(db, data.subject_ids)
        tutor.subjects = subjects

    db.commit()
    db.refresh(tutor)
    return tutor


def delete_tutor_by_telegram_id(db: Session, telegram_id: int) -> bool | None:
    tutor = db.query(Tutor).filter(Tutor.telegram_id == telegram_id).first()
    if not tutor:
        return None

    db.delete(tutor)
    db.commit()
    return True


