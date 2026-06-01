import os
import json
from app.config import EMBEDDING_DIR

class EmbeddingStore:
    def __init__(self):
        os.makedirs(EMBEDDING_DIR, exist_ok=True)

    def save_embedding(self, student_id, name, embedding):
        path = os.path.join(EMBEDDING_DIR, f"{student_id}.json")

        data = {
            "student_id": student_id,
            "name": name,
            "embedding": embedding
        }

        with open(path, "w") as f:
            json.dump(data, f)

        return data

    def load_all_embeddings(self):
        embeddings = {}

        for file_name in os.listdir(EMBEDDING_DIR):
            if file_name.endswith(".json"):
                path = os.path.join(EMBEDDING_DIR, file_name)

                with open(path, "r") as f:
                    data = json.load(f)
                    embeddings[data["student_id"]] = data

        return embeddings

    def student_exists(self, student_id):
        path = os.path.join(EMBEDDING_DIR, f"{student_id}.json")
        return os.path.exists(path)