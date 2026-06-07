"""Tiny helper for the companion pack.

This placeholder script shows the kind of deterministic formatter helper a
skill may point to. It is intentionally small and conservative.
"""

from __future__ import annotations

from pathlib import Path


def normalize_heading_line(line: str) -> str:
    if line.startswith("## "):
        title = line[3:].strip()
        return f"## {title}\n"
    return line


def normalize_file(path: str) -> None:
    target = Path(path)
    lines = target.read_text(encoding="utf-8").splitlines(keepends=True)
    target.write_text(
        "".join(normalize_heading_line(line) for line in lines),
        encoding="utf-8",
    )


if __name__ == "__main__":
    raise SystemExit("Pass a file path to normalize_file() from a real wrapper.")
