from pathlib import Path

from fastapi import HTTPException, status

from app.config import settings


class FaceDetector:
    def detect_faces(self, image_path: Path) -> list[dict]:
        try:
            from deepface import DeepFace
        except ImportError as exc:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="DeepFace is not installed. Run: pip install -r requirements.txt",
            ) from exc
        except ValueError as exc:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"DeepFace dependency error: {exc}. Run: pip install tf-keras",
            ) from exc

        try:
            return DeepFace.extract_faces(
                img_path=str(image_path),
                detector_backend=settings.detector_backend,
                enforce_detection=True,
                align=True,
            )
        except Exception as exc:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Face detection failed: {exc}",
            ) from exc
