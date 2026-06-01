import numpy as np
from app.config import DISTANCE_THRESHOLD

class FaceMatcher:
    def cosine_distance(self, emb1, emb2):
        emb1 = np.array(emb1)
        emb2 = np.array(emb2)

        return 1 - np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))

    def distance_to_score(self, distance):
        score = max(0, 1 - distance)
        return round(score, 4)

    def find_best_match(self, query_embedding, known_embeddings):
        best_match = None
        best_distance = 999

        for student_id, student_data in known_embeddings.items():
            stored_embedding = student_data["embedding"]
            distance = self.cosine_distance(query_embedding, stored_embedding)

            if distance < best_distance:
                best_distance = distance
                best_match = student_data

        match_score = self.distance_to_score(best_distance)

        if best_distance <= DISTANCE_THRESHOLD:
            return {
                "matched": True,
                "student_id": best_match["student_id"],
                "name": best_match.get("name", ""),
                "distance": round(best_distance, 4),
                "match_score": match_score,
                "status": "MATCHED"
            }

        return {
            "matched": False,
            "student_id": None,
            "name": None,
            "distance": round(best_distance, 4),
            "match_score": match_score,
            "status": "UNKNOWN"
        }