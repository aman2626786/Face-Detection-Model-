def distance_to_score(distance: float, threshold: float) -> float:
    if threshold <= 0:
        return 0.0

    score = max(0.0, 1.0 - (distance / threshold))
    return round(score * 100, 2)
