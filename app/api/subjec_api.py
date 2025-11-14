from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db import crud_subject
from app.models.schemas import SubjectCreate, SubjectRead

router = APIRouter(prefix="/subjects", tags=["Subjects"])


@router.get("/", response_model=list[SubjectRead])
def get_subjects(db: Session = Depends(get_db)):
    return crud_subject.get_all_subjects(db)


@router.post("/", response_model=SubjectRead)
def add_subject(subject: SubjectCreate, db: Session = Depends(get_db)):
    return crud_subject.create_subject(db, subject)


@router.delete("/{subject_id}")
def delete_subject(subject_id: int, db: Session = Depends(get_db)):
    result = crud_subject.delete_subject(db, subject_id)

    if not result:
        raise HTTPException(status_code=404, detail="Subject not found")

    return {"status": "deleted"}
