# app/models/tutors.py
from sqlalchemy import Column, Integer, String, Float, Text, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

tutor_subjects = Table(
    "tutor_subjects",
    Base.metadata,
    Column("tutor_id", Integer, ForeignKey("tutors.id", ondelete="CASCADE"), primary_key=True),
    Column("subject_id", Integer, ForeignKey("subjects.id", ondelete="CASCADE"), primary_key=True),
)

class Tutor(Base):
    __tablename__ = "tutors"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, nullable=False, index=True)
    username = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    photo_url = Column(String(255), nullable=True)
    price_per_lesson = Column(Float, nullable=True)
    lesson_duration = Column(Integer, nullable=True)

    subjects = relationship(
        "Subject",
        secondary=tutor_subjects,
        back_populates="tutors",
        cascade="save-update",
        passive_deletes=True,
    )
