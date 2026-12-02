"""Pitch a Game in One Line -- make.fun entry (account 2, v3).

The pitch is built from three named segments and written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). Pure
standard library only: no network, no secrets, nothing read from
outside this repository. The entry is one line, 120 characters,
inside the 1-140 gate.
"""

import os

EM_DASH = chr(0x2014)

TITLE = "Second Draft"
PREMISE = "play the delete key of a cursed novel"
CONSEQUENCE = "every sentence you erase becomes the monster your hero must fight."

MIN_LENGTH = 1
MAX_LENGTH = 140


def build_pitch():
    """Assemble the single-line pitch from its named segments."""
    return TITLE + ": " + PREMISE + " " + EM_DASH + " " + CONSEQUENCE


def check_pitch(pitch):
    """Refuse anything that is not a valid one-line entry."""
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    if not MIN_LENGTH <= len(pitch) <= MAX_LENGTH:
        raise ValueError("pitch length out of gate: {}".format(len(pitch)))
    if not pitch.strip():
        raise ValueError("pitch must not be blank")
    return pitch


def output_dir():
    """MAKEFUN_OUTPUT_DIR when set, otherwise the harness default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, out_dir):
    """Write text to <out_dir>/entry.txt directly, world-readable."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(check_pitch(build_pitch()), output_dir())


if __name__ == "__main__":
    main()
