"""Emit the fridge's 2 AM group-chat verdict as entry.txt."""

import os
from pathlib import Path

# Sensor-log framing, a named culprit, a visualizable in-room act
# (cheese by the handful, standing in the light), and the hard
# twist saved for the final word.
FRIDGE_LOG = (
    "Sensor log, 2:05 AM, opening #4: Greg ate shredded cheese "
    "by the handful, standing in my light, dignity: pending."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_gate(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(line)}")
    if "\n" in line or not line.endswith("."):
        raise ValueError("entry must be exactly one short sentence")


def main() -> None:
    check_gate(FRIDGE_LOG)
    destination().write_text(FRIDGE_LOG + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
