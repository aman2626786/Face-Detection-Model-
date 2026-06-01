from app.core.face_matcher import FaceMatcher


def test_matcher_returns_best_match():
    matcher = FaceMatcher(threshold=0.2)
    result = matcher.match(
        [1.0, 0.0, 0.0],
        {
            "STU001": [[1.0, 0.0, 0.0]],
            "STU002": [[0.0, 1.0, 0.0]],
        },
    )

    assert result.matched is True
    assert result.student_id == "STU001"
    assert result.distance == 0.0


def test_matcher_returns_no_match_when_above_threshold():
    matcher = FaceMatcher(threshold=0.2)
    result = matcher.match([1.0, 0.0], {"STU001": [[0.0, 1.0]]})

    assert result.matched is False
    assert result.student_id is None
