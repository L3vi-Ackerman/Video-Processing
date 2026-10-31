import boto3
import os
from dotenv import load_dotenv
from botocore.client import Config

load_dotenv()

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("RUSTFS_URL"),
    aws_access_key_id=os.getenv("RUSTFS_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("RUSTFS_SECRET_KEY"),
    config=Config(signature_version="s3v4"),
    region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
)


class StorageService:
    def __init__(self) -> None:
        pass

    @staticmethod
    def get_bucket_name() -> str | None:
        return os.getenv("BUCKET_NAME")

    @staticmethod
    def generate_upload_url(
        key: str,
        expires_in: int = 3600,
    ) -> str:
        return s3.generate_presigned_url(
            ClientMethod="put_object",
            Params={
                "Bucket": StorageService.get_bucket_name(),
                "Key": key,
                "ContentType": "video/mp4",
            },
            ExpiresIn=expires_in,
        )

    @staticmethod
    def download_to_path(key: str, dest_path: str) -> str:
        bucket = StorageService.get_bucket_name()

        if bucket is None:
            raise ValueError("S3 BUCKET_NAME environment value not set")

        s3.download_file(
            Bucket=bucket,
            Key=key,
            Filename=dest_path,
        )

        return dest_path
