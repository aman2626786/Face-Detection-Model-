from fastapi import FastAPI

from app.api.routes_enrollment import router as enrollment_router
from app.api.routes_recognition import router as recognition_router
from app.api.routes_health import router as health_router

app = FastAPI(
    title="Face AI Attendance Service",
    description="Independent face detection and recognition microservice for attendance system",
    version="1.0.0"
)

app.include_router(health_router, prefix="/api")
app.include_router(enrollment_router, prefix="/api")
app.include_router(recognition_router, prefix="/api")