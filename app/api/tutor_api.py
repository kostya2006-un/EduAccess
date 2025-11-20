# app/api/tutor_api.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db import crud_tutor
from app.models.schemas import TutorCreate, TutorRead, TutorUpdate

router = APIRouter(prefix="/tutors", tags=["Tutors"])


@router.get("/", response_model=list[TutorRead])
def get_tutors(db: Session = Depends(get_db)):
    return crud_tutor.get_all_tutors(db)

@router.get("/{telegram_id}", response_model=TutorRead)
def get_tutor_by_telegram_id(telegram_id: int, db: Session = Depends(get_db)):
    tutor = crud_tutor.get_tutor_by_telegram_id(db, telegram_id)
    if not tutor:
        raise HTTPException(status_code=404, detail="Tutor not found")
    return tutor

@router.post("/", response_model=TutorRead)
def create_tutor(tutor: TutorCreate, db: Session = Depends(get_db)):
    existing = crud_tutor.get_tutor_by_telegram_id(db, tutor.telegram_id)
    if existing:
        raise HTTPException(status_code=400, detail="Tutor already exists")

    return crud_tutor.create_tutor(db, tutor)


@router.delete("/delete/{telegram_id}")
def delete_tutor(telegram_id: int, db: Session = Depends(get_db)):
    result = crud_tutor.delete_tutor_by_telegram_id(db, telegram_id)

    if not result:
        raise HTTPException(status_code=404, detail="Tutor not found")

    return {"status": "deleted"}

@router.put("/update/{telegram_id}", response_model=TutorRead)
def update_tutor_route(telegram_id: int, data: TutorUpdate, db: Session = Depends(get_db)):
    updated = crud_tutor.update_tutor(db, telegram_id, data)

    if not updated:
        raise HTTPException(status_code=404, detail="Tutor not found")

    return updated
