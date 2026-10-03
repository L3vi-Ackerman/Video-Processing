from uuid import UUID


class VideoHelperMixin:
    def generate_s3_key(self, id: UUID, name: str) -> str:
        return f"uploads/{id}/{name}"
