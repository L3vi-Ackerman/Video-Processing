from video.views import UploadVideoView, EnqueueVideoView
from django.urls import path

urlpatterns = [
    path(
        "upload/",
        UploadVideoView.as_view(),
    ),
    path(
        "<uuid:pk>/enqueue/",
        EnqueueVideoView.as_view(),
    ),
]
