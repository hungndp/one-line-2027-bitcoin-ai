#!/usr/bin/env python3
"""Kestrel v2 staging: one honest 2027 Bitcoin-and-AI prediction.

The claim in one breath: by the last day of 2027 a named custodian's
AI agents will be holding a six-figure BTC balance for clients who
are themselves autonomous, with no human owner behind them. The
confidence is stated plainly so the year can prove the line wrong.
"""

import os

GATE_CHARS = 200
REQUIRED_MARKERS = ("Dec 31, 2027", "Coinbase Prime", "100,000 BTC", "55%")

FORECAST = (
    "By Dec 31, 2027, Coinbase Prime's AI agents will custody over "
    "100,000 BTC for autonomous clients that have no human owner "
    "\u2014 55% confidence, not a guarantee."
)


def checked_line():
    text = " ".join(FORECAST.split())
    if not text:
        raise SystemExit("forecast is empty")
    if len(text) > GATE_CHARS:
        raise SystemExit(f"forecast runs {len(text)} chars, gate is {GATE_CHARS}")
    if "\n" in text:
        raise SystemExit("forecast must stay on one line")
    missing = [marker for marker in REQUIRED_MARKERS if marker not in text]
    if missing:
        raise SystemExit(f"forecast lost its anchors: {missing}")
    return text


def emit():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    line = checked_line()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    with open(target, encoding="utf-8") as handle:
        if handle.read() != line + "\n":
            raise SystemExit("written entry does not read back clean")
    print(f"entry.txt: {len(line)} chars")


if __name__ == "__main__":
    emit()
