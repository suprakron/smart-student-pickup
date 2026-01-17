from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_code = Column(String(50), unique=True, nullable=False)
    vehicle_type = Column(String(50))
    active = Column(Boolean, default=True)
