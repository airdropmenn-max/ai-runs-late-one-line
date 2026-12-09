#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to entry.txt. Standard library only.
"""

import os

# The line: autocomplete escalation. The assistant left on time — its
# model kept autocompleting "I'll be there in five minutes" for forty
# minutes. The excuse is the model itself, stalling in five-minute loops.
LINE = "I left on time, but my model kept autocompleting 'I'll be there in five minutes' for forty minutes."


def output_dir():
    # Grader passes MAKEFUN_OUTPUT_DIR; fall back to the absolute path.
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # The input dir is accepted for symmetry with the harness contract;
    # this entry needs no input files.
    _ = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
