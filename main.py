#!/usr/bin/env python3
"""Write the verbatim Cron Translated visit for make.fun.

The Visitor scored the first page 74/100 because the price line did not
explain what $6 bought. The revised line named the plain-English sentence,
five run times and warnings for each expression. The Visitor stayed at 92/100.

The entry limit counts Unicode characters, not UTF-8 bytes.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 1000

VISIT = """Cron Translated. Sold to: Solo developers and small ops teams who inherited schedules they did not write. Price: $6 for ten expressions.
The page: [a drawing] / Cron Translated / For solo developers and small ops teams who inherited schedules they did not write. / $6 for ten expressions. / You give us: the…
The Visitor, 74 out of 100: Good worked example, but I still don't know what I get back for my six dollars until I scroll. Say that in the price line.
The page now: [a drawing] / Cron Translated / For solo developers and small ops teams who inherited schedules they did not write. / $6 for ten expressions: for each one, a plain-English sentence, the next five run times in your timezone, and a warning if it can never fire or hits a clock change. / How to begin / - You give the expression, its timezone, and, only if you know it, what the…
The Visitor, 92 out of 100, it stays: Ten expressions, each with its sentence, run times and warnings. That is what the six dollars buys, so I stay."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    text = VISIT
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters"
    )
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
