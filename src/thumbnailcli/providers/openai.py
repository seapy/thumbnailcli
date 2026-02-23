import base64

from thumbnailcli.models import ThumbnailResult
from thumbnailcli.providers.base import BaseProvider


class OpenAIProvider(BaseProvider):
    @property
    def default_model(self) -> str:
        return "dall-e-3"

    @property
    def provider_name(self) -> str:
        return "openai"

    def generate(self, title: str) -> ThumbnailResult:
        from openai import OpenAI

        client = OpenAI(api_key=self.api_key)
        prompt = self.build_prompt(title)

        response = client.images.generate(
            model=self.model,
            prompt=prompt,
            size="1792x1024",
            response_format="b64_json",
            n=1,
        )

        image_bytes = base64.b64decode(response.data[0].b64_json)

        return ThumbnailResult(
            image_data=image_bytes,
            provider=self.provider_name,
            model=self.model,
            prompt=prompt,
        )
