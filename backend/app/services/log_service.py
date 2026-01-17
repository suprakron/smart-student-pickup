from app.models.pickup_log import PickupLog

def create_log(db, vehicle_code, student_name, status, reason=None):
    log = PickupLog(
        vehicle_code=vehicle_code,
        student_name=student_name,
        status=status,
        reason=reason
    )
    db.add(log)
    db.commit()
