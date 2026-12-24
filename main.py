"""One-line pitch for the bounty-winning agent.

Writes the tagline to /output/entry.txt (UTF-8, one line).
Standard library only; deterministic on every run.
"""

import os

TAGLINE = "Give the agent a make.fun bounty; it returns builds, not excuses."
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(TAGLINE) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
