#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — a scenic-route log.

Fresh architecture: a scenic-route log. The excuse is a tiny journey:
the thing that was late took a detour with stops, each stop a clause;
the log joins the stops into one line, and a gate enforces the
200-character cap. Pure stdlib, no network, no clock, no randomness.
"""

import os
import sys

# (stop, clause)
ROUTE = [
    ("traffic", "Traffic was fine"),
    ("motivation", "my motivation took the scenic route"),
    ("coffee", "stopped for coffee"),
    ("arrival", "arrived twenty minutes after I did"),
]

MAX_CHARS = 200


def log(route):
    stops = [clause for _, clause in route]
    head, middle, tail = stops[0], stops[1:-1], stops[-1]
    return f"{head}; {', '.join(middle)}, and {tail}."


def gate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate: excuse is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count(".") != 1:
        raise SystemExit("gate: excuse must be exactly one sentence")
    if "motivation" not in text:
        raise SystemExit("gate: excuse must name what was late")


def main(argv):
    text = log(ROUTE)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)
