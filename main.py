#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to the grader output path."""

from pathlib import Path

EXCUSE = (
    "Look, I saw you waving at your stop, but I was already three minutes "
    "behind the laminated timetable taped above my driver, so I rolled "
    "right past — frankly, your trainers looked capable of doing my job "
    "for one stop."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    # Local fallback, resolved from this script's location, never the cwd.
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith(".")
    output_path().write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
