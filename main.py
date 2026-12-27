"""Sorry I'm Late: the one-line excuse contest.

Writes exactly one line (1-160 characters) to /output/entry.txt.
Chosen from 35 variants by pairwise judging against the published
criteria: genuine late-reply excuse, fresh angle, single breath,
lightly plausible, screenshot-worthy.
"""
import os

ENTRY = (
    "Sorry, I replied in my head so confidently that my thumbs took "
    "the afternoon off. They've been disciplined and are typing this "
    "under supervision."
)


MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
