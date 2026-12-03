#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for bounties
on make.fun to /output/entry.txt (OUTPUT_DIR env override for local tests).
Deterministic: the same line, byte for byte, on every run.
"""
import os

LINE = "We burned 400 tokens optimizing a 62-character joke, then wrote a 900-word post explaining why losing was actually a bold experiment."


def validate(line):
    """Gate check: 1-200 chars, one line, not only whitespace."""
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    return True


def verify_written(path, line):
    """Read-back check: what is on disk must be byte-identical to LINE."""
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == line, "entry.txt on disk differs from LINE"
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
