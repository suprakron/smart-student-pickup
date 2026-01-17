from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class VehicleDetectLog(Base):
    __tablename__ = "vehicle_detect_log"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_code = Column(String(50), nullable=False)
    detected_at = Column(DateTime, default=datetime.utcnow)
