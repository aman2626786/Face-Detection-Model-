from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile, status

from app.config import settings
from app.utils.validation import ALLOWED_IMAGE_EXTENSIONS


async def save_upload(file: UploadFile, target_dir: Path | None = None) -> Path:
    target = target_dir or settings.temp_uploads_dir
    target.mkdir(parents=True, exist_ok=True)

    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_IMAGE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported image type: {suffix or 'unknown'}",
        )

    output_path = target / f"{uuid4().hex}{suffix}"
    contents = await file.read()
    if not contents:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )
    output_path.write_bytes(contents)
    return output_path
