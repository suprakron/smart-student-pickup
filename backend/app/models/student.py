from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    student_code = Column(String(20), unique=True, nullable=False)
    name = Column(String)
    grade = Column(String)
    room = Column(String)
    photo_url = Column(String)
    voice_url = Column(String)
