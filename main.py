"""Write the expired-session one-liner entry to the configured output path."""

import os
from pathlib import Path


def main() -> None:
    """Read entry.txt next to this script and write it to the output file."""
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    text = entry_path.read_text(encoding="utf-8")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_path = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
