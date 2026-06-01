import cv2
import requests
import time

API_URL = "http://localhost:8001/api/recognize-face"

def run_camera(camera_index=0, session_id="SESSION_TEST", camera_id="CAM_001"):
    cap = cv2.VideoCapture(camera_index)

    last_sent = 0
    interval = 5

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Live Face Camera", frame)

        current_time = time.time()

        if current_time - last_sent > interval:
            image_path = "data/temp_uploads/live_frame.jpg"
            cv2.imwrite(image_path, frame)

            with open(image_path, "rb") as img:
                response = requests.post(
                    API_URL,
                    data={
                        "session_id": session_id,
                        "camera_id": camera_id
                    },
                    files={
                        "image": img
                    }
                )

            print(response.json())

            last_sent = current_time

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()