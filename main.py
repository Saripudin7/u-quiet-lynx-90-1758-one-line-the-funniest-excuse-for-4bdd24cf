# SPDX-License-Identifier: MIT
"""Write one funny excuse for being late to work to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late — my cat fell asleep on my work shirt, so legally I work for her now."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
