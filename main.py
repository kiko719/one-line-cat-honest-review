#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.

Prints the single line (the entry) to stdout and, when a grader output
directory is available, writes it to answer.txt there. Python standard
library only; deterministic; exits 0.
"""

import os

LINE = "He buys the expensive food, I eat the box. He closes doors, I scream at them. I nap on his laptop. 10/10 servant."


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "answer.txt"), "w",
                  encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
