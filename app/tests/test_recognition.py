from app.schemas.recognition_schema import RecognitionResponse


def test_recognition_response_schema():
    response = RecognitionResponse(
        matched=False,
        threshold=0.68,
        message="No matching enrolled student found.",
    )

    assert response.student_id is None
    assert response.matched is False
