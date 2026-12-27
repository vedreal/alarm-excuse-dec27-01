"""Your Alarm Clock Writes Your Excuse Note.

The winning line from the candidate tournament in NOTES.md, written
verbatim (no trailing newline) to /output/entry.txt.
"""

import os

ENTRY = (
    "Please excuse him: I rang at 7, became the siren in his "
    "fire-truck dream, and he slept through the whole rescue."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
