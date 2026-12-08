"""Emit the single-line 2027 crypto and AI prediction to entry.txt.

Reads line.txt relative to this script and writes entry.txt deterministically.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the repository's line.txt verbatim to the configured output directory."""
    # Anchor to the script directory so execution from any working directory finds line.txt.
    line_path = Path(__file__).resolve().parent / "line.txt"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    entry_path = out_dir / "entry.txt"
    # Copy raw bytes to preserve exact UTF-8 encoding and trailing newline deterministically.
    entry_path.write_bytes(line_path.read_bytes())
    # Ensure world-readable permissions regardless of the caller's umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
