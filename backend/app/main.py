from fastapi import FastAPI
from app.routers import vehicle, pickup,vehicle_detect
from pydantic import BaseModel
from app.database import engine, Base  
from app.database import get_db
from app.models.vehicle_detect_log import VehicleDetectLog
from datetime import datetime

app = FastAPI(title="Smart Student Pickup")
app = FastAPI()
#app.include_router(vehicle.router)
#app.include_router(vehicle.router)
app.include_router(pickup.router)
app.include_router(vehicle_detect.router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"status": "Smart Student Pickup API Running"}
