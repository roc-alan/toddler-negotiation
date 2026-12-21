"""Emit the toddler negotiation one-liner (100 of 120 chars) for the judge."""

import os
from pathlib import Path

LINE = (
    "I'm not tired, my eyes are just practicing blinking for tomorrow "
    "— one more story to supervise them."
)


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
