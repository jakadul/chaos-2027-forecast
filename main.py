"""Entry generator for The 2027 Chaos Forecast Open."""

from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 140
DEFAULT_OUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

FORECAST_LINE = (
    'In October 2027\'s crisis, ATMs cap you at $40, mortgages hit 11%, '
    'and the grocer taps a chalkboard price: "Pay now\u2014it goes up at noon."'
)


def validate_forecast(text: str) -> str:
    """Validate that the forecast line meets competition constraints."""
    if not text or not text.strip():
        raise ValueError("Forecast text must be non-empty.")
    if "\n" in text or "\r" in text:
        raise ValueError("Forecast text must be a single line.")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Forecast exceeds {MAX_CHARS} characters (got {len(text)})."
        )
    encoded = text.encode("utf-8")
    if not encoded:
        raise ValueError("UTF-8 encoded forecast must be non-empty.")
    return text


def resolve_output_path() -> Path:
    """Return the destination path for entry.txt."""
    out_dir = Path(os.environ.get("ENTRY_OUT_DIR", DEFAULT_OUT_DIR))
    return out_dir / ENTRY_FILENAME


def write_entry(text: str, output_path: Path) -> Path:
    """Write the validated forecast line as UTF-8 and verify read-back."""
    validated = validate_forecast(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")

    read_back = output_path.read_text(encoding="utf-8")
    if read_back != validated:
        raise RuntimeError(
            f"Read-back verification failed for {output_path}: "
            f"expected {len(validated)} chars, got {len(read_back)}."
        )
    return output_path


def main() -> None:
    target = resolve_output_path()
    written = write_entry(FORECAST_LINE, target)
    byte_len = len(FORECAST_LINE.encode("utf-8"))
    print(f"Verified {len(FORECAST_LINE)} chars ({byte_len} UTF-8 bytes) at {written}")


if __name__ == "__main__":
    main()
