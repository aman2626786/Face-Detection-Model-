import os
import shutil
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.config import TEMP_UPLOAD_DIR
from app.core.face_embedder import FaceEmbedder
from app.core.face_matcher import FaceMatcher
from app.database.embedding_store import EmbeddingStore

router = APIRouter()

embedder = FaceEmbedder()
matcher = FaceMatcher()
store = EmbeddingStore()

os.makedirs(TEMP_UPLOAD_DIR, exist_ok=True)

@router.post("/recognize-face")
async def recognize_face(
    image: UploadFile = File(...),
    session_id: str = Form(None),
    camera_id: str = Form(None)
):
    try:
        image_path = os.path.join(TEMP_UPLOAD_DIR, f"recognize_{image.filename}")

        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

        query_embedding, face_area = embedder.get_embedding(image_path)
        known_embeddings = store.load_all_embeddings()

        if len(known_embeddings) == 0:
            raise HTTPException(status_code=404, detail="No enrolled students found")

        match_result = matcher.find_best_match(query_embedding, known_embeddings)

        return {
            "success": True,
            "session_id": session_id,
            "camera_id": camera_id,
            "result": match_result,
            "face_area": face_area
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))