import argparse
from pathlib import Path
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()


def _retrieve_upload_url():
    response = requests.post(
        f"{os.getenv('API_BASE_URL')}/video/upload/",
        data={"name": "cartoon"},
    )

    data = json.loads(response.content)

    return data["upload_url"]


def _upload_video(filePath: Path, upload_url: str):
    with filePath.open("rb") as f:
        response = requests.put(
            url=upload_url,
            data=f,
            headers={
                "Content-Type": "video/mp4",
            },
        )

        if response.ok:
            print("Video upload successful.")
        else:
            print("Failed to upload.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-f",
        "--fileName",
        type=Path,
        help="Absolute path of the video",
    )

    args = parser.parse_args()

    upload_url = _retrieve_upload_url()

    _upload_video(args.fileName, upload_url)
