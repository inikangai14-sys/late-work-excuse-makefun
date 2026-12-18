"""Write the one-line LateAgain App Store listing entry."""

import os
from pathlib import Path

ENTRY = (
    "LateAgain turns panic into a boss-ready excuse in 8 seconds: "
    "pick a tone, tap Send—'my 6:42 bus ghosted me, again.' "
    "Download before tomorrow's alarm lies."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
