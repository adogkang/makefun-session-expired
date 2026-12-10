"""Entry for the make.fun bounty in repo makefun-session-expired:
"Your Session Has Expired: The One-Line Version That Hurts".
Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = (
    "Your session has expired. Your login still works; "
    "everything you actually did does not."
)


def main() -> None:
    # Bounty gate: one line, 1-199 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
