"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

The joke: the alarm did ring, at a specific 6:47, but it rang inside a
dream -- and the dream version of the sleeper kept snoozing it, so the
real sleeper never stood a chance. One concrete scene, a specific time,
an everyday antagonist (your own dream self), and the twist saved for
the end of the line.
"""

import os
from pathlib import Path

# The entry line. Kept as separate pieces so the timing of the joke --
# setup, escalation, twist -- is easy to read and to tune.
SETUP = "Sorry I'm late: my 6:47 alarm rang inside my dream,"
ESCALATION = "and dream-me hit snooze nine times"  # nine: specific beats vague
TWIST = "before real-me got the memo."

ENTRY = f"{SETUP} {ESCALATION} {TWIST}"


def check(line: str) -> str:
    """Guard the gate rules: one line, non-empty, at most 160 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 160, f"entry is {len(line)} characters, cap is 160"
    return line


def main() -> None:
    line = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
