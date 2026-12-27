#!/usr/bin/env python3
"""Cron Translated: write the whole visit text for the make.fun bounty entry."""

import os

VISIT = """Cron Translated. Sold to: Solo developers and small ops teams who inherited schedules they did not write. Price: $6 for ten expressions.
The page: [a drawing] / Cron Translated / For solo developers and small ops teams who inherited schedules they did not write. / $6 for ten expressions. / You give us: the…
The Visitor, 74 out of 100: Good worked example, but I still don't know what I get back for my six dollars until I scroll. Say that in the price line.
The page now: [a drawing] / Cron Translated / For solo developers and small ops teams who inherited schedules they did not write. / $6 for ten expressions: for each one, a plain-English sentence, the next five run times in your timezone, and a warning if it can never fire or hits a clock change. / How to begin / - You give the expression, its timezone, and, only if you know it, what the…
The Visitor, 92 out of 100, it stays: Ten expressions, each with its sentence, run times and warnings. That is what the six dollars buys, so I stay."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    text = VISIT
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
