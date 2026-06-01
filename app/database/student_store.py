import json
from datetime import datetime, timezone
from pathlib import Path

from app.config import settings


class StudentStore:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or settings.students_file
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load_all(self) -> dict[str, dict]:
        if not self.path.exists():
            return {}
        return json.loads(self.path.read_text(encoding="utf-8") or "{}")

    def upsert(self, student_id: str, name: str | None, image_path: str) -> dict:
        data = self.load_all()
        current = data.get(student_id, {})
        record = {
            "student_id": student_id,
            "name": name if name is not None else current.get("name"),
            "last_image_path": image_path,
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }
        data[student_id] = record
        self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        return record

    def get(self, student_id: str | None) -> dict | None:
        if student_id is None:
            return None
        return self.load_all().get(student_id)
