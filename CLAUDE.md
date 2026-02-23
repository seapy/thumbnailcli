# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install / reinstall after code changes
uv tool install -e .

# Run
thumbnailcli "제목"
thumbnailcli -p openai "제목"
thumbnailcli -p gpt-image "제목"
```

## Architecture

Single-command CLI. `cli.py` resolves the API key, instantiates the provider, calls `generate()`, passes the result through `image.process_thumbnail()`, and writes the JPEG.

**Key resolution order** (`config.py`): `--api-key` flag → environment variable → `~/.thumbnailcli.toml`. `gpt-image` falls back to the `[openai]` section when its own section is absent.

**Provider pattern** (`providers/`): `get_provider(name)` factory returns a `BaseProvider` subclass. Each provider implements `generate(title) -> ThumbnailResult` and inherits `build_prompt()`. Adding a new provider means creating a new file in `providers/` and registering it in `providers/__init__.py` and `cli.py`'s `PROVIDERS` list.

**Image post-processing** (`image.py`): All provider outputs are normalized to 1920×1080 JPEG via `ImageOps.fit` (center crop) + binary search over JPEG quality to guarantee < 2 MB.

## Providers

| name | model | default |
|---|---|---|
| `gemini` | `imagen-4.0-generate-001` | yes |
| `openai` | `dall-e-3` | |
| `gpt-image` | `gpt-image-1` | |
