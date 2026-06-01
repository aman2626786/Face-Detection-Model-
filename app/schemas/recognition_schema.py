from pydantic import BaseModel, Field


class RecognitionRequest(BaseModel):
    image_path: str = Field(..., min_length=1)


class RecognitionResponse(BaseModel):
    student_id: str | None = None
    name: str | None = None
    matched: bool
    score: float | None = None
    distance: float | None = None
    threshold: float
    message: str


class ClassroomFace(BaseModel):
    face_index: int
    student_id: str | None = None
    name: str | None = None
    matched: bool
    score: float | None = None
    distance: float | None = None
    box: dict[str, int] | None = None


class ClassroomRecognitionResponse(BaseModel):
    face_count: int
    faces: list[ClassroomFace]
