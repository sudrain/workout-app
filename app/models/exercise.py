from sqlalchemy import Column, Integer, String, Text
from app.models import Base

class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)
    muscle_group = Column(String(50), nullable=True) 