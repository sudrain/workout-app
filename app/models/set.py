from sqlalchemy import Column, Integer, Float, ForeignKey, text
from sqlalchemy.orm import relationship
from app.models import Base

class Set(Base):
    __tablename__ = "sets"

    id = Column(Integer, primary_key=True, index=True)
    workout_id = Column(Integer, ForeignKey("workouts.id", ondelete="CASCADE"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False)
    weight = Column(Float, nullable=True)      # вес в кг
    duration = Column(Float, nullable=True)      # продолжительность
    reps = Column(Integer, nullable=False, default=1, server_default=text("1"))     # количество повторений
    order = Column(Integer, nullable=False)    # порядковый номер подхода в тренировке

    # Связи
    workout = relationship("Workouts", back_populates="sets")
    exercise = relationship("Exercise")