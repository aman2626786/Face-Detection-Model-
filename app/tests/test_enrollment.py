from app.schemas.enrollment_schema import EnrollmentResponse


def test_enrollment_response_schema():
    response = EnrollmentResponse(
        student_id="STU001",
        name="Test Student",
        enrolled=True,
        embedding_count=1,
        message="Student enrolled successfully.",
    )

    assert response.student_id == "STU001"
    assert response.enrolled is True
