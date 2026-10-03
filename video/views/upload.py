from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from video.serializers import UploadVideoSerializer
from video.services.storage import StorageService


class UploadVideoView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = UploadVideoSerializer

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)

        assert response.data is not None

        _id = response.data["id"]
        name = request._data["name"]

        s3_key = f"uploads/{_id}/{name}"
        signed_url = StorageService.generate_upload_url(key=s3_key)

        return Response(
            {
                "id": _id,
                "upload_url": signed_url,
            },
            status=status.HTTP_202_ACCEPTED,
        )
