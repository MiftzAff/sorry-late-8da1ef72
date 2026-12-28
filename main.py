"""Sorry I'm Late — the funniest one-line excuse for replying late.

The excuse could only happen inside a messaging app. Beat one is the
tiny accident: a heart-reaction, tapped by mistake — the smallest
possible gesture a thumb can make. Beat two is the wildly
disproportionate panic — a full day of it — because in the sender's
head that little heart read as a marriage proposal. The lateness is
explained inside the punchline itself ("panicked for a day"), never
bolted on, and the escalation lands on the final word: proposed.
No dead phone, no lost
signal, no replied-in-my-head — just one accidental heart and a day
spent recovering from almost proposing.

Writes exactly that one line, UTF-8 with a trailing newline, to
entry.txt in the output directory (/output by default, or
$MAKEFUN_OUTPUT_DIR when set). The line stays a single line of at
most 160 characters.
"""

import os
import sys

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "Sorry — I accidentally heart-reacted to your message "
    "and panicked for a day like I'd just proposed."
)


def validated_line() -> str:
    """Return the excuse after checking caps and both joke beats.

    Beat one is the accidental heart-reaction up front; beat two is
    the proposal panic closing the line. Both ends are asserted, so
    a later edit cannot quietly blunt either beat.
    """
    line = LINE.strip()
    assert line, "excuse line must not be empty"
    assert "\n" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, "excuse line exceeds the cap"
    assert line.startswith("Sorry — I accidentally heart-reacted"), (
        "accidental heart-reaction must open the line"
    )
    assert line.endswith("just proposed."), "proposal must close the line"
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-line excuse as UTF-8; return 0 on success."""
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
