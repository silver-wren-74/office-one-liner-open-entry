#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes a single short joke about office life to /output/entry.txt.
The line: a named coworker, an exact time and number, a lie, and a
social consequence that lands as an action by a second person.
"""

import os

LINE = (
    "Mara snoozed her 6:47 alarm 11 times, then emailed 'stuck in traffic' "
    "from the office car park \u2014 her boss forwarded it to the whole team "
    "with a photo of her car."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
