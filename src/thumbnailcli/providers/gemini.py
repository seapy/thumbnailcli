from thumbnailcli.models import ThumbnailResult
from thumbnailcli.providers.base import BaseProvider


class GeminiProvider(BaseProvider):
    @property
    def default_model(self) -> str:
        return "imagen-4.0-generate-001"

    @property
    def provider_name(self) -> str:
        return "gemini"

    def generate(self, title: str) -> ThumbnailResult:
        from google import genai

        client = genai.Client(api_key=self.api_key)
        prompt = self.build_prompt(title)

        response = client.models.generate_images(
            model=self.model,
            prompt=prompt,
            config={"number_of_images": 1, "aspect_ratio": "16:9"},
        )

        image_bytes = response.generated_images[0].image.image_bytes

        return ThumbnailResult(
            image_data=image_bytes,
            provider=self.provider_name,
            model=self.model,
            prompt=prompt,
        )
