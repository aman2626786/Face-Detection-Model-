# Face AI Service API Documentation

Base URL:

```text
http://127.0.0.1:8080
```

## Health

```http
GET /health
```

Returns service status.

## Enroll Student From Local Path

```http
POST /enrollment
Content-Type: application/json
```

```json
{
  "student_id": "STU001",
  "name": "Test Student",
  "image_path": "data/enrolled_images/student.jpg"
}
```

The image must contain exactly one face. The generated embedding is stored in `data/embeddings/embeddings.json`.

## Enroll Student From Camera Frame

```http
POST /enrollment/camera
Content-Type: multipart/form-data
```

Fields:

- `student_id`
- `name`
- `pose`
- `file`

The frontend captures five poses:

- `straight`
- `left`
- `right`
- `up`
- `down`

## Recognize From Local Path

```http
POST /recognition
Content-Type: application/json
```

```json
{
  "image_path": "data/test_images/test.jpg"
}
```

Returns `matched`, `student_id`, `name`, `score`, `distance`, and `threshold`.

## Classroom Recognition From Camera Frame

```http
POST /recognition/classroom/camera
Content-Type: multipart/form-data
```

Field:

- `file`

Returns all detected faces and matched students.

## Optional Classroom Multi-Face Detection

```http
POST /recognition/classroom
Content-Type: application/json
```

```json
{
  "image_path": "data/test_images/classroom.jpg"
}
```

Returns one match result per detected face.
