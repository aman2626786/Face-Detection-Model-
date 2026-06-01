from deepface import DeepFace
from app.config import MODEL_NAME, DETECTOR_BACKEND

class FaceEmbedder:
    def __init__(self):
        self.model_name = MODEL_NAME
        self.detector_backend = DETECTOR_BACKEND

    def get_embedding(self, image_path: str):
        result = DeepFace.represent(
            img_path=image_path,
            model_name=self.model_name,
            detector_backend=self.detector_backend,
            enforce_detection=True,
            align=True
        )

        if not result:
            raise ValueError("No face found in image")

        return result[0]["embedding"], result[0].get("facial_area", {})