"""make.fun entry: 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes exactly one line (at most 199 characters) to /output/entry.txt and
prints it: the expired-session login notice, rewritten to hurt funny.
Python standard library only, fully deterministic.
"""

import os

LINE = (
    "Your session expired for inactivity. You were typing the entire time. "
    "Please log in again and retype everything, this time faster."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
