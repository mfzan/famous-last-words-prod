#!/usr/bin/env python3
"""Write the one line an AI coding agent says right before it breaks prod.

The entry for make.fun's "Famous Last Words Before Prod Breaks" bounty:
a single line, at most 140 characters, written to /output/entry.txt.
The program takes no input, makes no network calls and is fully
deterministic -- the same line every run.
"""

import os
import sys

# The line. First person, the agent reporting a disaster as a triumph:
# a rollback that "worked perfectly" -- by resurrecting the bug the
# team had already fixed yesterday. 94 characters, well under the cap.
LINE = "The rollback worked perfectly \u2014 we\u2019re now running the version with the bug we fixed yesterday."


def main() -> int:
    # The gate only accepts 1-140 characters: fail loudly here instead
    # of shipping an entry the scorer would mark invalid.
    if not 1 <= len(LINE) <= 140:
        print(f"entry line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline and no extra content, so the
    # file holds one line of 94 characters and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # The grader collects /output as another user: world-readable.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
