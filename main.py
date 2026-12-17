"""Generate a one-line umbrella excuse for vanishing in the rain.

Joke design:
- First-person umbrella voice grounded in physical umbrella trauma: snapped
  ribs and turning inside out in public at a crowded bus stop.
- Escalates the absurdity by contrasting a violent windstorm with a minor
  drizzle, then lands a 4-word twist ("I faked my own theft") that reframes
  every mysterious umbrella disappearance as intentional self-preservation.
"""

from __future__ import annotations

import os
from pathlib import Path

LINE = (
    "Last storm, a gust snapped two of my ribs and flipped me inside out "
    "at a crowded bus stop—so when today's drizzle started, I faked my own theft."
)


def validate_entry(text: str) -> str:
    """Ensure the generated excuse is a single non-empty line within 280 chars."""
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no line breaks.")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"Entry length must be 1-280 chars, got {len(text)}.")
    return text


def main() -> None:
    line = validate_entry(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
