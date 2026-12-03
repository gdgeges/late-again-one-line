"""Late Again: Funniest One-Line Excuse.

Writes one line to /output/entry.txt: the excuse an employee gives
the boss for turning up late, played completely straight. The text
is fixed, so every run produces the same file.

First draft. The premise: he was not late leaving, and not late
arriving -- he arrived on time, at the office next door, and sat
through their meeting. The draft still spent its ending on the
coffee break spelling the situation out.

Revision (kept): the coffee break and the building next door are
gone. What he was doing in the meeting -- taking notes -- carries
the laugh, and "before anyone thought to ask who I was" lets the
wrong office land without a word of explanation. One arc, no tail:
arrived on time, sat through the whole meeting, took notes, and
only then did anyone wonder who he was.
"""

import os
from pathlib import Path

LINE = (
    "I arrived at nine, sat through a whole meeting, and was "
    "taking notes before anyone thought to ask who I was."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
