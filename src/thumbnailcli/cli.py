from __future__ import annotations

from pathlib import Path

import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from thumbnailcli.config import resolve_api_key
from thumbnailcli.image import process_thumbnail
from thumbnailcli.providers import get_provider

console = Console(stderr=True)

PROVIDERS = ["gemini", "openai", "gpt-image"]


@click.command()
@click.argument("title")
@click.option("-p", "--provider", "provider_name",
              type=click.Choice(PROVIDERS),
              default="gemini", show_default=True,
              help="Image generation provider.")
@click.option("-m", "--model", default=None, help="Provider model name override.")
@click.option("-o", "--output", type=click.Path(path_type=Path),
              default=Path("thumbnail.jpg"), show_default=True,
              help="Output file path.")
@click.option("--api-key", default=None, help="API key (overrides env and config).")
@click.option("--config", "config_file", type=click.Path(path_type=Path), default=None,
              help="Config file path (default: ~/.thumbnailcli.toml).")
@click.option("--list-providers", is_flag=True, default=False,
              help="List supported providers and exit.")
def main(
    title: str,
    provider_name: str,
    model: str | None,
    output: Path,
    api_key: str | None,
    config_file: Path | None,
    list_providers: bool,
):
    """Generate a YouTube thumbnail for TITLE."""

    if list_providers:
        for p in PROVIDERS:
            click.echo(p)
        return

    resolved_key = resolve_api_key(provider_name, api_key, config_file)
    if not resolved_key:
        raise click.UsageError(
            f"No API key found for provider '{provider_name}'. "
            "Set it via --api-key, environment variable, or ~/.thumbnailcli.toml."
        )

    ProviderClass = get_provider(provider_name)
    provider = ProviderClass(model=model, api_key=resolved_key)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task(f"Generating thumbnail with {provider.provider_name}/{provider.model}...", total=None)

        result = provider.generate(title)

        progress.update(task, description="Processing image (1920×1080, JPEG)...")
        final_bytes = process_thumbnail(result.image_data)

    output.write_bytes(final_bytes)
    size_kb = len(final_bytes) / 1024
    console.print(f"[green]Saved[/green] {output} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
