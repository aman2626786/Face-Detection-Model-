# Over All Flow: 
1. Student face enroll karega
2. Student ka face embedding generate karega
3. Camera/live image se face detect karega
4. Stored embeddings se compare karega
5. Live score/confidence ke saath result return karega

# Tech Stack: 
Backend API      → FastAPI
Face framework   → DeepFace
Recognition      → FaceNet512 / ArcFace
Detector         → RetinaFace or OpenCV first
Database first   → JSON files / SQLite
Database final   → Supabase/PostgreSQL
Live camera      → OpenCV


# Final Model Structure: 
face_ai_service/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── api/
│   │   ├── routes_enrollment.py
│   │   ├── routes_recognition.py
│   │   └── routes_health.py
│   │
│   ├── core/
│   │   ├── face_detector.py
│   │   ├── face_embedder.py
│   │   ├── face_matcher.py
│   │   ├── live_camera.py
│   │   └── score_calculator.py
│   │
│   ├── database/
│   │   ├── embedding_store.py
│   │   ├── student_store.py
│   │   └── attendance_client.py
│   │
│   ├── schemas/
│   │   ├── enrollment_schema.py
│   │   ├── recognition_schema.py
│   │   └── response_schema.py
│   │
│   ├── utils/
│   │   ├── image_utils.py
│   │   ├── logger.py
│   │   └── validation.py
│   │
│   └── tests/
│       ├── test_enrollment.py
│       ├── test_recognition.py
│       └── test_matcher.py
│
├── data/
│   ├── enrolled_images/
│   ├── test_images/
│   ├── temp_uploads/
│   └── embeddings/
│
├── notebooks/
│   ├── 01_model_testing.ipynb
│   ├── 02_threshold_testing.ipynb
│   └── 03_live_camera_test.ipynb
│
├── scripts/
│   ├── enroll_student.py
│   ├── test_image.py
│   └── run_camera.py
│
├── docs/
│   ├── API_DOCUMENTATION.md
│   ├── INTEGRATION_GUIDE.md
│   └── MODEL_REPORT.md
│
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── run.py