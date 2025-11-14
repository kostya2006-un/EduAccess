# app/db/crud_tutor.py
from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.tutors import Tutor
from app.models.subjects import Subject
from app.models.schemas import TutorCreate


def get_all_tutors(db: Session) -> List[Tutor]:
    return db.query(Tutor).all()

def get_tutor_by_telegram_id(db: Session, telegram_id: int) -> Optional[Tutor]:
    return db.query(Tutor).filter(Tutor.telegram_id == telegram_id).first()

def create_tutor(db: Session, tutor: TutorCreate) -> Tutor:
    db_tutor = Tutor(
        telegram_id=tutor.telegram_id,
        username=tutor.username,
        description=tutor.description,
        photo_url=str(tutor.photo_url) if tutor.photo_url else None,
        price_per_lesson=tutor.price_per_lesson,
        lesson_duration=tutor.lesson_duration,
    )

    # если переданы subject_ids
    if tutor.subject_ids:
        subjects = db.query(Subject).filter(Subject.id.in_(tutor.subject_ids)).all()
        db_tutor.subjects = subjects

    db.add(db_tutor)
    db.commit()
    db.refresh(db_tutor)
    return db_tutor


def delete_tutor_by_telegram_id(db: Session, telegram_id: int) -> bool | None:
    tutor = db.query(Tutor).filter(Tutor.telegram_id == telegram_id).first()
    if not tutor:
        return None

    db.delete(tutor)
    db.commit()
    return True
