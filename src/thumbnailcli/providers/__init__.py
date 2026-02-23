from thumbnailcli.providers.base import BaseProvider


def get_provider(name: str) -> type[BaseProvider]:
    if name == "gemini":
        from thumbnailcli.providers.gemini import GeminiProvider
        return GeminiProvider
    elif name == "openai":
        from thumbnailcli.providers.openai import OpenAIProvider
        return OpenAIProvider
    elif name == "gpt-image":
        from thumbnailcli.providers.gpt_image import GptImageProvider
        return GptImageProvider
    else:
        raise ValueError(f"Unknown provider: {name}")
