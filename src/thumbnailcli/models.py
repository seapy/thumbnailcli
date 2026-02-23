from dataclasses import dataclass


@dataclass
class ThumbnailResult:
    image_data: bytes
    provider: str
    model: str
    prompt: str
