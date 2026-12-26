#!/usr/bin/env python3
"""Campaign entrypoint: writes the one-line 2030 prediction to /output/entry.txt."""

MIN_CHARS = 140
MAX_CHARS = 172
ENTRY_TEXT = "The National Refrigerator Warranty Board denies your yogurt's expiration dispute after its IoT lid confirms you opened it at 3:14 AM; reorder via the same app."
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    length = len(entry)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(f"entry length {length} outside [{MIN_CHARS}, {MAX_CHARS}]")


def main() -> None:
    import os

    validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
