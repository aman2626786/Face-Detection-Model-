import argparse
import requests


def main() -> None:
    parser = argparse.ArgumentParser(description="Enroll a student image.")
    parser.add_argument("student_id")
    parser.add_argument("image_path")
    parser.add_argument("--name")
    parser.add_argument("--api", default="http://127.0.0.1:8080/enrollment")
    args = parser.parse_args()

    response = requests.post(
        args.api,
        json={"student_id": args.student_id, "name": args.name, "image_path": args.image_path},
        timeout=120,
    )
    print(response.status_code)
    print(response.text)


if __name__ == "__main__":
    main()
