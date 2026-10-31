from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from video.helpers import VideoHelperMixin
from video.serializers import UploadVideoSerializer
from video.services.storage import StorageService
from video.models import Video


class UploadVideoView(CreateAPIView, VideoHelperMixin):
    permission_classes = [AllowAny]
    serializer_class = UploadVideoSerializer

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)

        assert response.data is not None

        _id = response.data["id"]
        name = response.data["name"]

        s3_key = self.generate_s3_key(_id, name=name)

        try:
            video = Video.objects.get(id=_id)

            if not video.s3Key:
                video.s3Key = s3_key
                video.save(update_fields=["s3Key"])

        except Exception:
            pass

        signed_url = StorageService.generate_upload_url(key=s3_key)

        return Response(
            {
                "id": _id,
                "upload_url": signed_url,
            },
            status=status.HTTP_202_ACCEPTED,
        )
