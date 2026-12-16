#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze one more time.

The joke is built around a very human piece of morning logic: the
person in bed right now outsources responsibility to a slightly later
version of themselves.  Nine minutes is the classic snooze interval,
so naming that exact gap makes the excuse feel lived-in rather than
generic, and it quietly sets up the trap -- when those nine minutes
run out, the supposedly responsible future self turns out to be the
same sleepy person, and he makes exactly the same choice.  The
punchline is deliberately saved for the final short sentence so the
line lands on the twist instead of explaining it away.

Keeping the entry to a single sentence pair also keeps it inside the
competition gate: one line of UTF-8 text, between 1 and 120
characters, written to ``entry.txt`` inside the directory named by
the ``OUTPUT_DIR`` environment variable (``/output`` when the
variable is not set, which is where the grader looks).  The program
uses only the Python standard library, reads no input, touches no
network, and writes the identical bytes on every run, so grading the
same program twice always produces the same entry.
"""

import os
from pathlib import Path

# The entry itself: setup first (deferring responsibility nine
# minutes into the future), punchline last (that future self snoozes
# too).  99 characters, comfortably under the 120-character cap.
ENTRY = (
    "I hit snooze so the me nine minutes from now can finally be "
    "the responsible one. He hit snooze too."
)


def check_entry(text: str) -> None:
    """Fail loudly if the entry would ever break the gate.

    The gate wants one line of 1-120 characters that is not only
    whitespace.  Checking here means a future edit to the joke can
    never silently ship an entry that gets refused before judging.
    """
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    """Write the one-line excuse to ``$OUTPUT_DIR/entry.txt``."""
    check_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
