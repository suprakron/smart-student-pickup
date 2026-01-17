from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime

from app.database import get_db
from app.models.vehicle_detect_log import VehicleDetectLog
from app.models.student import Student

router = APIRouter(prefix="/api/vehicle", tags=["Vehicle Detect"])


class VehicleDetectRequest(BaseModel):
    vehicle_code: str
    detected_at: datetime


@router.post("/detect")
def detect_vehicle(payload: VehicleDetectRequest, db: Session = Depends(get_db)):
    log = VehicleDetectLog(
        vehicle_code=payload.vehicle_code, detected_at=payload.detected_at
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    student = (
        db.query(Student).filter(Student.student_code == payload.vehicle_code).first()
    )
    if student:
        return {
            "status": "matched",
            "vehicle_code": payload.vehicle_code,
            "student": {
                "id": student.id,
                "student_code": student.student_code,
                "name": student.name,
                "grade": student.grade,
                "room": student.room,
                "photo_url": student.photo_url,
                "voice_url": student.voice_url,
            },
        }
    return {"status": "success", "id": log.id, "vehicle_code": log.vehicle_code}


@router.get("/latest")
def get_latest_detect(db: Session = Depends(get_db)):
    log = (
        db.query(VehicleDetectLog).order_by(VehicleDetectLog.detected_at.desc()).first()
    )

    if not log:
        return {"status": "empty"}

    student = db.query(Student).filter(Student.student_code == log.vehicle_code).first()

    if student:
        return {
            "status": "matched",
            "vehicle_code": log.vehicle_code,
            "student": {
                "name": student.name,
                "grade": student.grade,
                "room": student.room,
                "photo_url": student.photo_url,
                "voice_url": student.voice_url,
            },
        }

    return {
        "status": "not_found",
        "vehicle_code": log.vehicle_code,
    }
