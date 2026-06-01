from pathlib import Path

from fastapi import HTTPException, status

from app.config import settings

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def validate_image_path(image_path: str) -> Path:
    raw_path = Path(image_path.strip().strip('"'))
    candidates = [raw_path]
    if not raw_path.is_absolute():
        candidates = [
            Path.cwd() / raw_path,
            settings.base_dir / raw_path,
        ]

    path = next((candidate for candidate in candidates if candidate.exists() and candidate.is_file()), None)

    if path is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Image not found on server. Use an absolute file path for developer testing, or use camera capture from the frontend.",
                "received_path": image_path,
                "checked_paths": [str(candidate) for candidate in candidates],
            },
        )

    if path.suffix.lower() not in ALLOWED_IMAGE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported image type: {path.suffix}",
        )

    return path
