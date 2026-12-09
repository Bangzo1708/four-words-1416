#!/usr/bin/env python3
"""Write one regretted spoken line, with the room around it."""

import os
from pathlib import Path


CONTEXT_PARTS = (
    "Seven of us round the kitchen table",
    "Dad's will still open",
)

SPEECH_PARTS = (
    "So we're selling",
    "before he's even cold?",
)


def build_entry() -> str:
    context = ", ".join(CONTEXT_PARTS) + "."
    speech = " ".join(SPEECH_PARTS)
    return f"{context} '{speech}'"


def main() -> None:
    entry = build_entry()
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
