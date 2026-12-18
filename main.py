"""An excuse for the last Christmas cookie, offered without shame.

Leaving a single cookie out for Santa reads less like generosity
and more like a household under rationing, and nobody wants to be
judged by a man with a list and a sack of socks. Eating it was
reputation management for the whole family.
"""

import os

LINE = (
    "I ate it for Santa: one cookie left out looks like rationing, "
    "and I'm not risking socks again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
