from datetime import date
from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle
from app.models.permission import PickupPermission
from app.models.student import Student
from app.services.log_service import create_log

def check_vehicle_permission(db: Session, vehicle_code: str):
    vehicle = db.query(Vehicle).filter(
        Vehicle.vehicle_code == vehicle_code,
        Vehicle.active == True
    ).first()

    if not vehicle:
        return {"status": "denied", "reason": "vehicle_not_found"}

    today = date.today()

    permissions = db.query(
        PickupPermission, Student
    ).join(Student).filter(
        PickupPermission.vehicle_id == vehicle.id,
        PickupPermission.start_date <= today,
        PickupPermission.end_date >= today
    ).all()

    if not permissions:
        return {"status": "denied", "reason": "no_permission"}

    students = []
    for p, s in permissions:
        students.append({
            "name": s.name,
            "grade": s.grade,
            "room": s.room,
            "type": p.type
        })

    return {
        "status": "allowed",
        "vehicle_type": vehicle.vehicle_type,
        "students": students
    }
