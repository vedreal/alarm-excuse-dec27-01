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
    # Reviser gate re-check: UTF-8 text of 1 to 200 characters, not only
    # white space, exactly one line, and no trailing newline, so the
    # judge reads the excuse note exactly as scored in NOTES.md.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
