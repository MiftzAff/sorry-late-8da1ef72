"""Sorry I'm Late: the one-line excuse contest (make.fun program/v1).

Blind push: a fresh specific-scene premise (the perfect shower reply lost
down the drain) replaces the bombed blind1 line. Chosen from 48 fresh
variants by pairwise tournament against the published criteria — genuine
late excuse, surprise, single breath, lightly plausible, and a punch
that lands on the last word.
Writes one line (1-160 chars) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR overrides the output directory for local grading.
"""
import os

LINE = (
    "Sorry — I wrote you a perfect reply in the shower and, like all "
    "my best ideas, it went straight down the drain."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
