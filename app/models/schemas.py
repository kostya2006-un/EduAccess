from pydantic import BaseModel, HttpUrl
from typing import Optional, List

# === SUBJECT ===

class SubjectBase(BaseModel):
    name: str

class SubjectCreate(SubjectBase):
    pass

class SubjectRead(SubjectBase):
    id: int

    class Config:
        orm_mode = True


# === STUDENT ===

class StudentBase(BaseModel):
    username: Optional[str] = None
    age: Optional[int] = None
    bio: Optional[str] = None
    photo_url: Optional[str] = None

class StudentCreate(StudentBase):
    telegram_id: int
    subject_ids: Optional[List[int]] = None

class StudentUpdate(BaseModel):
    username: Optional[str] = None
    age: Optional[int] = None
    bio: Optional[str] = None
    photo_url: Optional[str] = None
    subject_ids: Optional[List[int]] = None

class StudentRead(StudentBase):
    id: int
    telegram_id: int
    subjects: List[SubjectRead] = []

    class Config:
        orm_mode = True

# === TUTOR ===

class TutorBase(BaseModel):
    username: Optional[str] = None
    description: Optional[str] = None
    photo_url: Optional[str] = None
    price_per_lesson: Optional[float] = None
    lesson_duration: Optional[int] = None

class TutorCreate(TutorBase):
    telegram_id: int
    subject_ids: Optional[List[int]] = None

class TutorUpdate(BaseModel):
    username: Optional[str] = None
    description: Optional[str] = None
    photo_url: Optional[str] = None
    price_per_lesson: Optional[float] = None
    lesson_duration: Optional[int] = None
    subject_ids: Optional[List[int]] = None

class TutorRead(TutorBase):
    id: int
    telegram_id: int
    subjects: List[SubjectRead] = []

    class Config:
        orm_mode = True
