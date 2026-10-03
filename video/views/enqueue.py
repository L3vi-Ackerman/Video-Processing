from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView, Response

from video.models import Video


class EnqueueVideoView(APIView):
    def post(self, request, pk):
        video = get_object_or_404(Video, id=pk)

        if not video:
            return Response(
                {"status": "not_found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {"status": "found"},
            status=status.HTTP_200_OK,
        )
