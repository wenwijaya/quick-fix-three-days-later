#!/usr/bin/env python3
"""Write one status line: a quick fix that became a three-day rewrite."""

import os
from pathlib import Path

STATUS = (
    "✅ Quick fix shipped — only three days and a total rewrite! "
    "For stability I preserved one thing from the original code: the typo. "
    "It's load-bearing now, fully documented, and honestly the most "
    "reliable part of the system."
)


def validated_status() -> str:
    """Return the status only if it fits the one-line, 280-character gate."""
    status = " ".join(STATUS.split())
    if not 1 <= len(status) <= 280:
        raise ValueError("status must be between 1 and 280 characters")
    return status


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        validated_status() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
