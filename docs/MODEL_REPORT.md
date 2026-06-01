# Model Report

## Milestone Status

- Milestone 1: Project folder and FastAPI setup completed.
- Milestone 2: DeepFace embedding generation implemented in `app/core/face_embedder.py`.
- Milestone 3: Student enrollment API implemented with local JSON embedding store.
- Milestone 4: Recognition API implemented with cosine distance and live confidence score.
- Milestone 5: Local webcam script implemented in `scripts/run_camera.py`.
- Milestone 6: Multi-student testing supported by storing multiple students and multiple embeddings per student.
- Milestone 7: Integration documentation added in `docs/`.
- Milestone 8: Optional multi-face classroom detection added at `/recognition/classroom`.

## Model Configuration

Default settings are in `app/config.py`:

- DeepFace model: `Facenet`
- Detector backend: `opencv`
- Distance metric: cosine
- Recognition threshold: `0.68`

## Score Calculation

The matcher computes cosine distance between the query embedding and every enrolled embedding. The lowest distance wins.

```text
matched = best_distance <= threshold
score = max(0, 1 - best_distance / threshold) * 100
```

## Data Storage

- Student records: `data/embeddings/students.json`
- Face embeddings: `data/embeddings/embeddings.json`
- Attendance events: `data/embeddings/attendance_log.jsonl`

## Testing Recommendation

Enroll at least 3 students with 2-3 clear images per student. Test with:

- same image used during enrollment
- different image of the same student
- unknown student image
- classroom/group image

Tune `recognition_threshold` after collecting real test distances.
