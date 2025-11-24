from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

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
    age = Column(Integer, nullable=True)
    bio = Column(String(500), nullable=True)
    photo_url = Column(String(300), nullable=True)

    subjects = relationship(
        "Subject",
        secondary=student_subjects,
        back_populates="students",
        cascade="save-update",
        passive_deletes=True,
    )
