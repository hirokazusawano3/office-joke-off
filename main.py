#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — the entry program.

The joke lives in one-liner.txt: one sentence about office life. The
setup is a line every employee has signed — "other duties as
assigned" — and the punchline is eleven years of finding out the job
was the other duties all along.

This program checks the joke is a single sentence inside the gate
and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 199  # the bounty's gate
# The setup is a clause in every job description; the punchline is the career.


def load_joke(path: Path = LINE_FILE) -> str:
    """Return the one-sentence joke, refusing a two-sentence bit."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the joke-off allows one")
    line = lines[0]
    if len(line) > MAX_CHARS:
        raise SystemExit(f"{len(line)} characters: the gate stops at {MAX_CHARS}")
    if line.count(".") + line.count("!") + line.count("?") != 1:
        raise SystemExit("exactly one sentence: setup, turn and punchline in a single breath")
    return line


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_joke()))


if __name__ == "__main__":
    main()
