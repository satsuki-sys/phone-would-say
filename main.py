#!/usr/bin/env python3
"""The funniest thing a phone would say if it could talk.

Writes one line, in the phone's own voice, to /output/entry.txt.
Stdlib only, deterministic, no network, no reads outside the repo.
"""

import os

LINE = "I'm at 1% and you're still scrolling \u2014 don't look at me like that, you did this."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
