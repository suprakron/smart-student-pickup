from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.database import Base

class PickupPermission(Base):
    __tablename__ = "pickup_permissions"

    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    student_id = Column(Integer, ForeignKey("students.id"))
    type = Column(String)  # permanent / temporary
    start_date = Column(Date)
    end_date = Column(Date)
