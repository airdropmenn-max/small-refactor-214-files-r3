#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry (R3).

Writes a single commit-message line to ``entry.txt`` in the output
directory: the funniest line an AI agent could post after its "small
refactor" quietly touched 214 files.

The joke, in one mechanism: the smallest possible cause ("moved one
comma") against the largest possible effect, and the effect is a
concrete consequence rather than a shrug — 214 files did not merely
tag along, they *filed a noise complaint*. A comma move is silent;
a formal complaint about noise is the absurd, bureaucratic opposite.
Deadpan understatement up front, named fallout at the end.

Standard library only, no network, no input files. The output is
fully deterministic: the same bytes on every run.
"""

import os
import sys

# The entry — one line, 69 characters, UTF-8. Gate: 1-140 chars.
ENTRY = "small refactor: moved one comma and 214 files filed a noise complaint"

MAX_CHARS = 140


def resolve_output_dir():
    """Output dir: $MAKEFUN_OUTPUT_DIR when set, else the grader's /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return override
    return "/output"


def validate(line):
    """The bounty judges exactly one line of 1-140 characters. Refuse
    to ship anything outside that gate, loudly, here."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line)))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # C1 gate: the line must be about a small refactor touching 214
    # files — a line without the number loses to any line that has it.
    if "214" not in line:
        raise ValueError("entry must mention the 214 files")


def run():
    # The task hands us no input files; $MAKEFUN_INPUT_DIR is accepted
    # (and tolerated when absent) so the program behaves the same under
    # the grader's /input mount and under plain env-var invocation.
    _ = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    validate(ENTRY)
    os.makedirs(resolve_output_dir(), exist_ok=True)
    path = os.path.join(resolve_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(run())
    sys.exit(0)
