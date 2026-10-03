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
    region_name="us-east-1",
)


class StorageService:
    def __init__(self) -> None:
        pass

    @staticmethod
    def generate_upload_url(key: str, expires_in: int = 3600) -> str:
        return s3.generate_presigned_url(
            ClientMethod="put_object",
            Params={
                "Bucket": "video-upload",
                "Key": key,
                "ContentType": "video/mp4",
            },
            ExpiresIn=expires_in,
        )
