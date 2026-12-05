"""Gold or Bitcoin: One Line, One Year Out.

Writes the single line naming the better store of value a year from
today, with its reason, to /output/entry.txt.

Call (as of 5 December 2026): GOLD. Gold spot is ~$3,795/oz, up ~1.8%
on the day and sitting near $3,800, absorbing the flight to safety
after weak US jobs data. Bitcoin is ~$42,400, down ~17% in 24 hours
after a flash crash to ~$41,400 on ~$3.8B of forced liquidations,
and down ~29% in a week. A store of value that can shed a sixth of
itself in a day on leverage unwinds is not the safer vault for the
next year; gold's steady central-bank buying keeps bidding it even
as real yields stay high.

Gate (per the kit brief): UTF-8 text of 1 to 140 characters, not only
white space, a single line. On top of the kit gate, the entry must
name its pick, tie it to a concrete market fact from 5 December
2026, and face the main risk in its own pick (yields rising).
"""

import os

LINE = (
    "Gold: Bitcoin fell 17% in a day on liquidations, while gold at "
    "$3,800 absorbs the flight to safety \u2014 central banks buy "
    "even as yields rise."
)


def main() -> None:
    text = LINE
    # Gate: 1 to 140 characters, not only white space.
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert text.strip(), "entry is only white space"
    # Gate: one clean line.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing space"
    # Gate: a complete sentence, with no wasted words.
    assert text.endswith("."), "entry must end with a period"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: the line must name the pick, tie it to a concrete dated
    # market fact, and face the main risk in its own pick. If any
    # of those is edited away, the line loses the argument, so the
    # gate refuses it.
    assert text.startswith("Gold:"), "entry must name its pick"
    assert "Bitcoin" in text, "entry must name the other side"
    assert "17%" in text, "entry must cite the dated market fact"
    assert "$3,800" in text, "entry must cite the gold price"
    assert "yields rise" in text, "entry must face the risk in its own pick"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()
