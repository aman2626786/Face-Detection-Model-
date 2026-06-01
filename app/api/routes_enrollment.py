import os
import shutil
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.config import TEMP_UPLOAD_DIR
from app.core.face_embedder import FaceEmbedder
from app.database.embedding_store import EmbeddingStore

router = APIRouter()

embedder = FaceEmbedder()
store = EmbeddingStore()

os.makedirs(TEMP_UPLOAD_DIR, exist_ok=True)

@router.post("/enroll-face")
async def enroll_face(
    student_id: str = Form(...),
    name: str = Form(...),
    image: UploadFile = File(...)
):
    try:
        image_path = os.path.join(TEMP_UPLOAD_DIR, f"{student_id}_{image.filename}")

        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

        embedding, face_area = embedder.get_embedding(image_path)

        saved = store.save_embedding(
            student_id=student_id,
            name=name,
            embedding=embedding
        )

        return {
            "success": True,
            "message": "Student face enrolled successfully",
            "student_id": student_id,
            "name": name,
            "face_area": face_area
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))