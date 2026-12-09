"""Write the funniest one-line commit message for a 'small refactor'
that quietly touched 214 files, to /output/entry.txt.

Deterministic: a single string literal, no randomness, no time,
no network, no external input.
"""

import os

ENTRY = "refactor: tiny cleanup, just 214 files and 24,000 lines, changed nothing important, all tests pass, ship it!"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
