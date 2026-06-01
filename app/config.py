import os
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "Facenet512")
DETECTOR_BACKEND = os.getenv("DETECTOR_BACKEND", "retinaface")

DISTANCE_THRESHOLD = float(os.getenv("DISTANCE_THRESHOLD", "0.35"))
MATCH_SCORE_THRESHOLD = float(os.getenv("MATCH_SCORE_THRESHOLD", "0.70"))

EMBEDDING_DIR = "data/embeddings"
TEMP_UPLOAD_DIR = "data/temp_uploads"
ENROLLED_IMAGE_DIR = "data/enrolled_images"