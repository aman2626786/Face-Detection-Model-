from fastapi import APIRouter
from app.config import MODEL_NAME, DETECTOR_BACKEND

router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "success": True,
        "service": "Face AI Service",
        "status": "running",
        "model": MODEL_NAME,
        "detector": DETECTOR_BACKEND
    }