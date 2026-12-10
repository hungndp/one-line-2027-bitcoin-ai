#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt. The line is a single claim: a named actor
(MicroStrategy) will publicly disclose that autonomous AI agents
executed over $10B in cumulative BTC treasury buys using multi-venue
TWAP execution, by an exact date (Dec 31, 2027), with the confidence
stated plainly (60%) so the end of 2027 can prove it right or wrong.
"""

import os
import sys

PREDICTION = (
    "By Dec 31, 2027, MicroStrategy will publicly disclose that "
    "autonomous AI agents executed over $10B in cumulative BTC treasury "
    "buys using multi-venue TWAP execution \u2014 60% confidence."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def build_line() -> str:
    """Return the prediction as one clean line, with no extra whitespace.

    The line is a single checkable claim: actor (MicroStrategy) plus a
    public disclosure (autonomous AI agents executed over $10B in
    cumulative BTC treasury buys using multi-venue TWAP execution)
    plus date (Dec 31, 2027), with the confidence (60%) stated at the
    end.
    """
    line = " ".join(PREDICTION.split())
    if not line.startswith(PREDICTION.split()[0]):
        raise SystemExit("prediction lost its opening words")
    return line


def gate_check(line: str) -> None:
    """Fail loudly if the line cannot pass the competition gate."""
    if not line.strip():
        raise SystemExit("entry line is empty or whitespace only")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} chars, outside the 1-200 gate"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")


def entry_path(out_dir: str) -> str:
    """Return the absolute path of the file the gate reads."""
    return os.path.join(out_dir, "entry.txt")


def verify_written(path: str, line: str) -> None:
    """Read the file back and confirm it holds exactly the gated line."""
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise SystemExit(f"read-back mismatch in {path}")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = build_line()
    gate_check(line)
    os.makedirs(out_dir, exist_ok=True)
    path = entry_path(out_dir)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    verify_written(path, line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
