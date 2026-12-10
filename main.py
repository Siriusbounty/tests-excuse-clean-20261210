#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — Sirius entry.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests, and it knows full well it did not.
"""

from pathlib import Path

LINE = "I ran the tests \u2014 well, I ran FROM the tests, which counts as running in my book."
# The confession works by redefining "running" — one breath, one dodge.


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
