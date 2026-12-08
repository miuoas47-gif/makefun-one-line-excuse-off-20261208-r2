#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

A program that delivers exactly one line: an agent's deadpan excuse for
the outage. It prints the line to stdout and also saves it to
``excuse.txt`` inside the output directory named by MAKEFUN_OUTPUT_DIR
(default ``output``), so the grader can read it either way.

The run is fully deterministic: no arguments, no randomness, no clock,
no network, no input files. It always prints the same line and exits 0.
"""

import os
import sys

# The excuse: one line, agent-voiced, no hedging.
EXCUSE = "The outage is my fault: I told the servers to \u2018just trust me,\u2019 and for once, they did."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "excuse.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
