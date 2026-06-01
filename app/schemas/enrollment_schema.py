from pydantic import BaseModel, Field


class EnrollmentRequest(BaseModel):
    student_id: str = Field(..., min_length=1)
    name: str | None = None
    image_path: str = Field(..., min_length=1)


class EnrollmentResponse(BaseModel):
    student_id: str
    name: str | None = None
    enrolled: bool
    embedding_count: int
    message: str
