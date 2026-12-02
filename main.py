"""Pitch a Game in One Line -- make.fun entry (account 2, v3, revised).

Reviser rewrite: the pitch is assembled by a small object model instead
of the builder's free functions. A Pitch is a list of clauses joined by
fixed separators; a Gatekeeper validates the assembled line against the
competition gate (1-140 characters, exactly one line); an EntryWriter
persists it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure standard library only. No network, no secrets, nothing read from
outside this repository. The entry text itself is unchanged: one line,
120 characters.
"""

import os
import sys

SEPARATOR_TITLE = ": "
SEPARATOR_DASH = " \u2014 "

CLAUSES = (
    "Second Draft",
    "play the delete key of a cursed novel",
    "every sentence you erase becomes the monster your hero must fight.",
)

GATE_MIN = 1
GATE_MAX = 140

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


class Pitch:
    """A one-line pitch made of ordered clauses and separators."""

    def __init__(self, clauses, separators):
        self._clauses = tuple(clauses)
        self._separators = tuple(separators)

    @classmethod
    def second_draft(cls):
        return cls(CLAUSES, (SEPARATOR_TITLE, SEPARATOR_DASH))

    def render(self):
        parts = [self._clauses[0]]
        for separator, clause in zip(self._separators, self._clauses[1:]):
            parts.append(separator)
            parts.append(clause)
        return "".join(parts)


class Gatekeeper:
    """Rejects any line that fails the competition gate."""

    def __init__(self, minimum=GATE_MIN, maximum=GATE_MAX):
        self._minimum = minimum
        self._maximum = maximum

    def approve(self, line):
        if line != line.strip():
            raise ValueError("pitch must not have leading or trailing space")
        if "\n" in line or "\r" in line:
            raise ValueError("pitch must be a single line")
        if not self._minimum <= len(line) <= self._maximum:
            raise ValueError(
                "pitch length {} outside gate {}-{}".format(
                    len(line), self._minimum, self._maximum
                )
            )
        return line


class EntryWriter:
    """Writes the approved pitch straight to entry.txt, world-readable."""

    def __init__(self, out_dir):
        self._out_dir = out_dir

    @classmethod
    def from_environment(cls):
        return cls(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)

    def write(self, text):
        os.makedirs(self._out_dir, exist_ok=True)
        path = os.path.join(self._out_dir, OUTPUT_FILENAME)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        return path


def run():
    pitch = Pitch.second_draft().render()
    approved = Gatekeeper().approve(pitch)
    path = EntryWriter.from_environment().write(approved)
    sys.stdout.write("wrote {} ({} chars)\n".format(path, len(approved)))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
