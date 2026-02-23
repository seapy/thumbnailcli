import os
from pathlib import Path

try:
    import tomllib
except ImportError:
    import tomli as tomllib  # type: ignore


DEFAULT_CONFIG_PATH = Path.home() / ".thumbnailcli.toml"

ENV_KEYS = {
    "gemini": "GEMINI_API_KEY",
    "openai": "OPENAI_API_KEY",
    "gpt-image": "OPENAI_API_KEY",
}


def load_config(config_path: Path | None = None) -> dict:
    path = config_path or DEFAULT_CONFIG_PATH
    if not path.exists():
        return {}
    with open(path, "rb") as f:
        return tomllib.load(f)


def resolve_api_key(provider: str, cli_key: str | None = None, config_path: Path | None = None) -> str | None:
    if cli_key:
        return cli_key

    env_var = ENV_KEYS.get(provider)
    if env_var:
        env_val = os.environ.get(env_var)
        if env_val:
            return env_val

    config = load_config(config_path)
    key = config.get(provider, {}).get("api_key")
    if key:
        return key

    # gpt-image shares the same key as openai
    if provider == "gpt-image":
        return config.get("openai", {}).get("api_key")

    return None
