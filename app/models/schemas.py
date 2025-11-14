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
    telegram_id: int
    username: Optional[str] = None

class StudentCreate(StudentBase):
    subject_ids: Optional[List[int]] = None   # <-- список ID предметов

class StudentRead(StudentBase):
    id: int
    subjects: List[SubjectRead] = []          # <-- возвращаем предметы
    class Config:
        orm_mode = True

# === TUTOR ===
class TutorBase(BaseModel):
    telegram_id: int
    username: Optional[str] = None
    description: Optional[str] = None
    photo_url: Optional[HttpUrl] = None
    price_per_lesson: Optional[float] = None
    lesson_duration: Optional[int] = None

class TutorCreate(TutorBase):
    subject_ids: Optional[List[int]] = None   # <-- список ID предметов

class TutorRead(TutorBase):
    id: int
    subjects: List[SubjectRead] = []
    class Config:
        orm_mode = True
