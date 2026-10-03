from rest_framework import serializers
from video.models import Video


class UploadVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Video

        fields = (
            "id",
            "name",
            "s3Key",
            "created_at",
        )

        read_only_fields = (
            "id",
            "s3Key",
            "created_at",
        )
