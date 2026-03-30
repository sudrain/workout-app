from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models import Base

class Workout(Base):
    __tablename__ = "workouts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    # Связь с пользователем (обратная связь будет добавлена в модель User)
    user = relationship("User", back_populates="workouts")

    # Связь с подходами
    sets = relationship("Set", back_populates="workouts", cascade="all, delete-orphan")