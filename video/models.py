from django.db import models

from base.models.base import AbstractBaseModel


class Video(AbstractBaseModel):
    name = models.CharField(
        max_length=128,
        null=False,
        blank=False,
    )

    s3Key = models.CharField(
        max_length=500,
        null=False,
        blank=False,
    )

    meta_data = models.JSONField(
        default=dict,
        null=True,
        blank=True,
    )
