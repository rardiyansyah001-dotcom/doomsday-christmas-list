#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single doomsday prediction line to /output/entry.txt.

The line names a concrete end-of-the-world date and a short funny
reason, and the date is the joke: December 25 is Christmas Day, so
the apocalypse arrives as Santa's verdict - the whole planet lands
on the naughty list, and Christmas is called off, Earth included.
"""

import os

# The prediction: date + reason in one line, 1-200 chars, no wind-up.
PREDICTION = (
    "December 25, 2031 \u2014 Santa checks his list twice, finds the "
    "whole planet naughty, and calls off Christmas, Earth included."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PREDICTION
    if not text.strip() or not 1 <= len(text) <= 200:
        raise SystemExit("prediction must be 1-200 non-blank characters")
    # The judge's first criterion is naming an end-of-the-world date:
    # refuse a line that carries no 4-digit year at all.
    if not any(
        token.isdigit() and len(token) == 4 for token in text.split()
    ):
        raise SystemExit("prediction must name a year")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
