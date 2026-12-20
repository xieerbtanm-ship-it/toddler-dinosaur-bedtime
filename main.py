#!/usr/bin/env python3
"""Write a toddler's one-line negotiation to the entry file."""

from pathlib import Path


ENTRY_LINE = (
    "Okay I eat one tree, then you read the dinosaur book, "
    "then I am a dinosaur so I don't have bedtime."
)
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path(__file__).resolve().parent / "output" / "entry.txt"


def validate_entry(line: str) -> None:
    """Ensure the entry is a single line within the allowed length."""
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line without line breaks.")
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if not 1 <= len(line) <= 120:
        raise ValueError(
            f"Entry must be between 1 and 120 characters; got {len(line)}."
        )


def write_entry(line: str) -> Path:
    """Write the entry, preferring /output and falling back locally."""
    validate_entry(line)
    content = line + "\n"
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUTPUT.write_text(content, encoding="utf-8")
        return PRIMARY_OUTPUT
    except OSError:
        FALLBACK_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_OUTPUT.write_text(content, encoding="utf-8")
        return FALLBACK_OUTPUT


def main() -> None:
    output_path = write_entry(ENTRY_LINE)
    print(f"Wrote {len(ENTRY_LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()
