# SPDX-License-Identifier: MIT
"""Write one funny excuse for being late to work to /output/entry.txt.

Deterministic and dependency-free: the same line on every run, so the
replay matches the live run byte for byte.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my alarm clock and I are in couples therapy, "
    "and today it refused to communicate."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
