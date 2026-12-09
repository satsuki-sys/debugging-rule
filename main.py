#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (<=200 characters) to /output/entry.txt.

Trap: the silent failure -- a step that reports success while changing
nothing, hiding behind a green check. Move: check the thing it was
supposed to change actually changed; one assert catches it.
"""

import os

RULE = (
    "When a step reports success, check the thing it was supposed to "
    "change actually changed \u2014 silent failures hide behind green "
    "checks, and one assert catches them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
