"""The Printer Excuse Open — make.fun bounty entry.

Writes one line of text to /output/entry.txt (160 characters max, UTF-8).
"""

import os

ENTRY = (
    "The printer saw the deadline, read the room, and chose violence — it only ever jams when the document actually matters."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
