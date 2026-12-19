#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM — make.fun entry.

Writes exactly one sentence (157 of max 180 characters) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

LINE = (
    "Family update, 2:07 AM, fourth opening: my sensor says the cheese "
    "bag is 40g lighter and he's still chewing, so I locked the crisper "
    "and alerted the toaster."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"gate: 1-180 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-empty line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)}/180 chars")


if __name__ == "__main__":
    main()
