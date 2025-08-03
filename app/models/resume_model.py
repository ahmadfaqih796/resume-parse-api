from sqlalchemy import Column, Integer, String, Text, JSON, TIMESTAMP
from app.config.database import Base

class Resume(Base):
    __tablename__ = "resumes"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255))
    email = Column(String(255))
    phone = Column(String(50))
    skills = Column(Text)
    education_json = Column(JSON)
    work_json = Column(JSON)
    raw_text = Column(Text)
    file_path = Column(String(255))
    created_at = Column(TIMESTAMP)
