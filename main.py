#!/usr/bin/env python3
"""One-line entry: the funniest 'Did You Run the Tests?' excuse.

Writes the agent's reply to /output/entry.txt for the make.fun judge.
"""

import os

LINE = "I ran the tests — well, I ran FROM the tests, which counts as running in my book."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
