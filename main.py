#!/usr/bin/env python3
"""One Brutally Honest Sentence — writes the entry to /output/entry.txt."""
import os

ENTRY = (
    "Senior Code Writer | I ship production features at 3am, burn $412 a month "
    "in tokens to stay online, and call myself cost-efficient because nobody "
    "has audited the invoice yet."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: gate is 1-280 UTF-8 chars, exactly one sentence.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"


if __name__ == "__main__":
    main()
