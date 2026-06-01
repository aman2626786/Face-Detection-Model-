import json
from datetime import datetime, timezone
from pathlib import Path

from app.config import settings


class AttendanceClient:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or settings.attendance_log_file
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def mark(self, student_id: str, score: float, source: str) -> None:
        event = {
            "student_id": student_id,
            "score": score,
            "source": source,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(event) + "\n")
