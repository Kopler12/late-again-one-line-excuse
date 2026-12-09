#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late — one sentence,
under 140 characters — to /output/entry.txt.

Standard library only; no third-party dependencies.
"""

# A good late excuse walks the line between believable and ridiculous.
import os

EXCUSE = (
    "I left on time, but my elevator got stuck between floors "
    "with a man practicing his trombone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
