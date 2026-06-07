"""Tiny placeholder script for the companion pack.

This is intentionally small. It shows the kind of deterministic helper a skill
might point to without pretending to be a full production collector.
"""

from __future__ import annotations

import json
from pathlib import Path


def collect_release_context(source_dir: str) -> dict[str, object]:
    """Return a tiny, stable context shape for release-note drafting."""
    root = Path(source_dir)
    return {
        "source_dir": str(root),
        "commits": [],
        "issues": [],
        "notes": ["Populate this with local release context before real use."],
    }


if __name__ == "__main__":
    print(json.dumps(collect_release_context("."), indent=2))
