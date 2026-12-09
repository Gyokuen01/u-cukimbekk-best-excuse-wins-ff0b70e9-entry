#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

A tiny program that writes one killer line: the funniest excuse for
missing a deadline, in a single sentence.

Deterministic: no network, no clock, no randomness — every run writes
the same line. The output directory defaults to /output (the harness
path) and can be overridden with MAKEFUN_OUTPUT_DIR for local runs.
"""

import os

EXCUSE = (
    "My laptop crashed, my backup was a screenshot, "
    "and the deadline filed a missing-persons report."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
