from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from datetime import datetime
from app.database import Base

class PickupLog(Base):
    __tablename__ = "pickup_logs"

    id = Column(Integer, primary_key=True)
    vehicle_code = Column(String)
    student_name = Column(String)
    status = Column(String)   # success / denied
    reason = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
