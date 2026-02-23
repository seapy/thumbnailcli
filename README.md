# thumbnailcli

A CLI tool for generating YouTube thumbnails from a video title using multiple AI image generation providers. Outputs 1920×1080 JPEG under 2MB.

## Installation

```bash
uv tool install git+https://github.com/seapy/thumbnailcli.git
```

## API Keys

Create `~/.thumbnailcli.toml` and add keys for the providers you want to use:

```toml
[gemini]
api_key = "AIza..."

[openai]
api_key = "sk-..."
```

`gpt-image` shares the same key as `openai` — no separate entry needed.

Alternatively, environment variables are also supported: `GEMINI_API_KEY`, `OPENAI_API_KEY`.

## Usage

```bash
thumbnailcli "TITLE" [options]
```

### Providers

| Provider | Model | Notes |
|---|---|---|
| `gemini` | imagen-4.0-generate-001 | Default |
| `openai` | dall-e-3 | 1792×1024 → resized to 1920×1080 |
| `gpt-image` | gpt-image-1 | quality=high, 1536×1024 → resized |

```bash
thumbnailcli "Python 10분 마스터하기"                        # default (gemini)
thumbnailcli -p openai "AI가 바꾸는 미래"
thumbnailcli -p gpt-image "요리 레시피: 김치찌개"
```

### Output

```bash
thumbnailcli "제목" -o my_thumbnail.jpg    # custom output path (default: thumbnail.jpg)
thumbnailcli "제목" -m imagen-4.0-ultra-generate-001   # override model
```

### Other options

```bash
thumbnailcli --list-providers              # list supported providers
thumbnailcli "제목" --api-key AIza...      # API key override
thumbnailcli "제목" --config ~/my.toml    # custom config file
```

## Output spec

- Format: JPEG
- Resolution: 1920×1080 (center-cropped)
- File size: guaranteed under 2MB (JPEG quality binary search)

## Reference

```
thumbnailcli TITLE [OPTIONS]

  -p, --provider [gemini|openai|gpt-image]  Image generation provider (default: gemini)
  -m, --model TEXT                          Model name override
  -o, --output PATH                         Output file (default: thumbnail.jpg)
      --api-key TEXT                        API key override
      --config PATH                         Config file (default: ~/.thumbnailcli.toml)
      --list-providers                      List supported providers and exit
```
