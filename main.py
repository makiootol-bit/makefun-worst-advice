"""Deterministic entry for the make.fun worst-advice one-liner bounty."""

import os
from pathlib import Path

ENTRY = (
    "'Never apologize first,' Dad said; Mom and I used sticky notes "
    "for 11 days, including one that just said 'soup?'"
)


def output_path() -> Path:
    """Return /output/entry.txt when writable, else a local fallback."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def validate_entry(text: str) -> None:
    """Hold the line to the kit gate: one line, 1-140 characters."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "\t" not in text, "entry must not contain tabs"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert len(text.encode("utf-8")) <= 140, "entry must fit 140 bytes"
    assert "  " not in text, "entry must not contain double spaces"


def main() -> None:
    validate_entry(ENTRY)
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
