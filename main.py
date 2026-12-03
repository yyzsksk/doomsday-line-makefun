"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a
short funny reason.

The line is "The world ends on March 14, 2030, when mathematicians
finally calculate the last digit of pi and the universe runs out of
numbers." — 130 characters, one line, deterministic: the same line is
written on every run.

Why this line: March 14 is Pi Day (3.14), so the date and the joke are
one idea, not two halves stapled together. Pi has no last digit, so
the mathematicians' triumph is also the punchline — the moment they
finish, the universe has no numbers left to count on, and it stops.
The joke turns on an impossible calculation finishing, not on a pun
about the date, and every word earns its place.
"""

from pathlib import Path

LINE = "The world ends on March 14, 2030, when mathematicians finally calculate the last digit of pi and the universe runs out of numbers."

# The three beats, in order: the date, the impossible calculation, the consequence.
# Keeping them separate makes the structure explicit — the first beat names
# the day (Pi Day), the second sets up the mathematicians' triumph, and the
# third delivers the cosmic punchline in the same breath.
PARTS = (
    "The world ends on March 14, 2030,",
    "when mathematicians finally calculate the last digit of pi",
    "and the universe runs out of numbers.",
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space, a single line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() and "\n" not in LINE, LINE
    assert " ".join(PARTS) == LINE, "parts must build the line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
