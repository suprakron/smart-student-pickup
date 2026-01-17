from fastapi import APIRouter, Depends
from datetime import date
from sqlalchemy.orm import Session
from app.database import SessionLocal, get_db
from app.services.pickup_service import check_vehicle_permission

router = APIRouter(prefix="/pickup")

@router.get("/check/{vehicle_code}")
def check_vehicle(vehicle_code: str):
    return {
        "vehicle_code": vehicle_code,
        "students": [
            {"name": "ด.ช.เอ", "grade": "ป.3/1"},
            {"name": "ด.ญ.บี", "grade": "ป.1/2"}
        ],
        "permission": "temporary"
    }

@router.get("/check/{vehicle_code}")
def check(vehicle_code: str, db: Session = Depends(get_db)):
    return check_vehicle_permission(db, vehicle_code)

