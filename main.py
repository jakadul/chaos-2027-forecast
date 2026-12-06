#!/usr/bin/env python3
"""Single-line forecast writer for The 2027 Chaos Forecast Open on make.fun."""

from pathlib import Path
import os
import sys

CHAR_LIMIT = 140
OUT_DIR_ENV = "ENTRY_OUT_DIR"
DEFAULT_OUT_DIR = "/output"
OUT_FILENAME = "entry.txt"

# Forecast line (k1_v1): anchors October 2027's crisis in banking liquidity
# ($40 ATM cap), credit (11% mortgages), and intraday price chaos at the grocer.
FORECAST_LINE = (
    'In October 2027\'s crisis, ATMs cap you at $40, mortgages hit 11%, '
    'and the grocer taps a chalkboard price: "Pay now\u2014it goes up at noon."'
)


def check_forecast(line: str) -> bytes:
    """Validate single-line UTF-8 constraints within the 140-character gate."""
    if not line or not line.strip():
        raise ValueError("Forecast line must not be empty or whitespace.")
    if "\n" in line or "\r" in line:
        raise ValueError("Forecast must be a single line without line breaks.")
    if len(line) > CHAR_LIMIT:
        raise ValueError(f"Forecast exceeds {CHAR_LIMIT} characters: {len(line)}")
    encoded = line.encode("utf-8")
    if len(encoded) > CHAR_LIMIT * 4:
        raise ValueError(f"Encoded UTF-8 payload exceeds safe byte bound: {len(encoded)}")
    return encoded


def target_file() -> Path:
    """Resolve destination path, supporting ENTRY_OUT_DIR for local tests."""
    root = os.environ.get(OUT_DIR_ENV, DEFAULT_OUT_DIR).strip() or DEFAULT_OUT_DIR
    return Path(root) / OUT_FILENAME


def emit_forecast() -> Path:
    """Validate, write, and verify the forecast line as UTF-8 bytes."""
    raw = check_forecast(FORECAST_LINE)
    dest = target_file()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    if dest.read_bytes() != raw:
        raise RuntimeError(f"Written bytes did not match expected forecast at {dest}")
    return dest


if __name__ == "__main__":
    emit_forecast()
    sys.exit(0)
