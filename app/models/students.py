# app/models/students.py
from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

# association table — many-to-many students <-> subjects
student_subjects = Table(
    "student_subjects",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id", ondelete="CASCADE"), primary_key=True),
    Column("subject_id", Integer, ForeignKey("subjects.id", ondelete="CASCADE"), primary_key=True),
)

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, nullable=False, index=True)
    username = Column(String(100), nullable=True)

    # many-to-many: напрямую к Subject (не к промежуточной модели)
    subjects = relationship(
        "Subject",
        secondary=student_subjects,
        back_populates="students",
        cascade="save-update",
        passive_deletes=True,
    )
