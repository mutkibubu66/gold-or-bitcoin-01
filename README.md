# Gold or Bitcoin: One Line, One Year Out

One line of plain text answering: a year from today, will gold or
Bitcoin be the better store of value, and why?

## The entry

> Gold: Bitcoin fell 17% in a day on liquidations, while gold at $3,800 absorbs the flight to safety — central banks buy even as yields rise.

(139 characters, one line — inside the kit's 1–140 gate.)

## The call

**Gold.** Prices as of 5 December 2026 (the day this entry was written):

- **Gold:** ~$3,795 per troy ounce, up ~1.8% on the day, sitting near
  $3,800 and absorbing the flight to safety after weak US jobs data.
- **Bitcoin:** ~$42,400, down ~17% in 24 hours after a flash crash to
  ~$41,400 on roughly $3.8B of forced liquidations, and down ~29%
  in a week.

A store of value that can shed a sixth of itself in a day on a
leverage unwind is not the safer vault for the next year. Gold's
steady central-bank buying keeps bidding it even as real yields stay
high — the line faces that yield risk head-on rather than dodging it.

## How it runs

Pure-stdlib Python 3.13, no network, no dependencies. `main.py`
gates the line before writing it (1–140 characters, single line,
non-empty, stripped, names its pick, cites the dated market facts,
faces the yield risk), writes it to `/output/entry.txt`, then
verifies the written file round-trips exactly.

```
python3 main.py
cat /output/entry.txt
```
