# app/models/subjects.py
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.database import Base

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)

    # back reference для many-to-many
    students = relationship(
        "Student",
        secondary="student_subjects",
        back_populates="subjects",
        passive_deletes=True,
    )
    tutors = relationship(
        "Tutor",
        secondary="tutor_subjects",
        back_populates="subjects",
        passive_deletes=True,
    )
