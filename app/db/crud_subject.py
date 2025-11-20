from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.subjects import Subject
from app.models.schemas import SubjectCreate


def get_all_subjects(db: Session):
    return db.query(Subject).all()


def create_subject(db: Session, subject: SubjectCreate):
    existing = db.query(Subject).filter(Subject.name == subject.name).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"Предмет '{subject.name}' уже существует"
        )

    db_subject = Subject(name=subject.name)
    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)
    return db_subject


def delete_subject(db: Session, subject_id: int):
    subject = db.query(Subject).filter(Subject.id == subject_id).first()

    if not subject:
        return None

    db.delete(subject)
    db.commit()
    return True
