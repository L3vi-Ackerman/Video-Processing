from pymediainfo import MediaInfo
import json
from abc import ABC, abstractmethod

from video.models import Video


class BaseImplementation(ABC):
    @abstractmethod
    def _execute(self):
        pass

    def start(self):
        self._execute()


class VideoProcessingPipeline(BaseImplementation):
    def __init__(
        self,
        id: str,
        video_path: str,
    ):
        self.video_id = id
        self.video_path = video_path

    def _execute(self):
        self._generate_metadata()
        self._update_record()

    def _generate_metadata(self):
        self.media_info = MediaInfo.parse(
            self.video_path,
            output="JSON",
        )

    def _update_record(self):
        video = Video.objects.get(id=self.video_id)
        video.metadata = json.loads(self.media_info)
        video.save(update_fields=["metadata"])
