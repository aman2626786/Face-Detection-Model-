import argparse
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.core.live_camera import run_live_camera


def main() -> None:
    parser = argparse.ArgumentParser(description="Run local webcam recognition.")
    parser.add_argument("--api", default="http://127.0.0.1:8080/recognition/classroom/camera")
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()
    run_live_camera(args.api, args.camera)


if __name__ == "__main__":
    main()
