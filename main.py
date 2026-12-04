#!/usr/bin/env python3
"""May the Fourth doomsday: the Force files a restraining order.

A one-line end-of-the-world prediction for make.fun's "The End Is
Nigh" bounty. The prediction names a date and a funny reason, and
the date carries the joke: May 4 is Star Wars Day ("May the
Fourth"), so the apocalypse arrives as the Force itself waking up,
looking at humanity, and filing a restraining order.
"""

import os
import re

# One line: a date plus a funny reason. 1-200 characters, no wind-up.
LINE = (
    "May 4, 2030 \u2014 the Force awakens, takes one look at humanity, "
    "and files a restraining order."
)

YEAR = re.compile(r"\b(\d{4})\b")


def check(line: str) -> None:
    """Refuse a line that is blank, too long, multi-line, or names no future year."""
    if not line.strip() or not 1 <= len(line) <= 200:
        raise SystemExit("prediction must be 1-200 non-blank characters")
    if "\n" in line.strip():
        raise SystemExit("prediction must be a single line")
    found = YEAR.search(line)
    if found is None or int(found.group(1)) < 2026:
        raise SystemExit("prediction must name a future year")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    check(LINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
