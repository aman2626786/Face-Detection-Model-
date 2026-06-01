# Integration Guide

## Setup

Install dependencies:

```powershell
pip install -r requirements.txt
```

DeepFace may download model weights on first use. If TensorFlow/DeepFace has issues on Python 3.13, use Python 3.10 or 3.11 in a virtual environment.

Start server:

```powershell
python run.py
```

Open frontend:

```text
http://127.0.0.1:8080/
```

Open Swagger docs:

```text
http://127.0.0.1:8080/docs
```

## Team Flow

1. Open the frontend.
2. Start camera.
3. Enroll each student with five guided poses.
4. Start classroom live recognition.
5. Check present students on the page and attendance logs in `data/embeddings/attendance_log.jsonl`.

## Scripts

Enroll:

```powershell
python scripts/enroll_student.py STU001 data/enrolled_images/student.jpg --name "Test Student"
```

Recognize:

```powershell
python scripts/test_image.py data/test_images/test.jpg
```

Webcam:

```powershell
python scripts/run_camera.py
```

In the webcam window, press `SPACE` to send the current frame and `Q` to quit.

## Frontend Integration Notes

For a college attendance frontend, call:

- `POST /enrollment/camera` for each guided enrollment pose.
- `POST /recognition/classroom/camera` for classroom camera frames.
