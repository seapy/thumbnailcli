from abc import ABC, abstractmethod

from thumbnailcli.models import ThumbnailResult


class BaseProvider(ABC):
    def __init__(self, model: str | None = None, api_key: str | None = None):
        self.model = model or self.default_model
        self.api_key = api_key

    @property
    @abstractmethod
    def default_model(self) -> str: ...

    @property
    @abstractmethod
    def provider_name(self) -> str: ...

    @abstractmethod
    def generate(self, title: str) -> ThumbnailResult: ...

    def build_prompt(self, title: str) -> str:
        return (
            f"YouTube thumbnail for a video titled '{title}'. "
            "Eye-catching, vibrant, high contrast, cinematic composition, "
            "professional photography style, no text overlays, 16:9 ratio."
        )
