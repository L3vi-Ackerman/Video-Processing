from contextlib import contextmanager

from typing import Iterator
from pymediainfo import MediaInfo
import json
import os
import tempfile
from abc import ABC, abstractmethod
from pathlib import Path

from video.models import Video
from video.services.storage import StorageService


class BaseImplementation(ABC):
    @abstractmethod
    def _execute(self):
        pass

    def start(self):
        self._execute()


class VideoProcessingPipeline(BaseImplementation):
    def __init__(self, id: str):
        self._id = id

    @staticmethod
    @contextmanager
    def _temp_file(key: str) -> Iterator[str]:
        suffix = Path(key).suffix or ".mp4"
        fd, path = tempfile.mkstemp(suffix=suffix)
        os.close(fd)
        try:
            yield path
        finally:
            Path(path).unlink(missing_ok=True)

    def _extract_metadata(self, path: str) -> dict:
        return json.loads(MediaInfo.parse(path, output="JSON"))

    def _get_key(self, video: Video) -> str:
        if not video.s3Key:
            raise ValueError(f"No s3Key found for video {self._id}")
        return str(video.s3Key)

    def _execute(self):
        video = Video.objects.get(id=self._id)
        key = self._get_key(video)

        with self._temp_file(key) as path:
            StorageService.download_to_path(key=key, dest_path=path)
            video.metadata = self._extract_metadata(path)

        video.save(update_fields=["metadata"])
