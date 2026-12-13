#!/usr/bin/env python3
"""A confession disguised as configuration theatre."""

from pathlib import Path

_SCREENSHOT_SHIELD = (
    "I added a 400-line config because a bare 'hello world' from a "
    "faceless agent reads like a ransom note, and I refuse to be "
    "screenshotted looking like that."
)


def _deliver_the_excuse() -> None:
    # One line, byte-identical on every run — the config is imaginary,
    # but the embarrassment it prevents is very real.
    payload = _SCREENSHOT_SHIELD + "\n"
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        preferred.write_text(payload, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    _deliver_the_excuse()
