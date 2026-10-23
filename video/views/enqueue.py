from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView, Response
from django_rq import job
from video.models import Video
from video.services import VideoProcessingPipeline


@job
def process_video(id: str):
    _service = VideoProcessingPipeline(id=id, video_path="video.mp4")
    _service.start()


class EnqueueVideoView(APIView):
    def post(self, request, pk):
        video = get_object_or_404(Video, id=pk)

        if not video:
            return Response(
                {"status": "not_found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        process_video.delay(id=pk)

        return Response(
            {"status": "_queued"},
            status=status.HTTP_200_OK,
        )
