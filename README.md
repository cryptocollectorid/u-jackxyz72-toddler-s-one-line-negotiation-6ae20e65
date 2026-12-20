# u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65

[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/cryptocollectorid/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/cryptocollectorid/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

**Toddler's One-Line Negotiation** — an entry for the
[make.fun bounty](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65).

A toddler, faced with peas on the plate and bedtime on the horizon,
opens negotiations with flawless small-child arithmetic: a pea is
round and green and clearly enormous, while a page is flat and thin —
so three peas for three stories is obviously a bargain for Mama.

The program writes exactly one line (93 of the allowed 120
characters) to `/output/entry.txt`:

> Deal: three peas, three stories — peas are bigger than pages, so really you're winning, Mama.

Before writing, `main.py` validates the line against the competition
gate: 1–120 characters, strictly one line (no newline or control
characters), no stray leading/trailing whitespace, and a clean UTF-8
round trip. After writing, it reads the file back and compares it
byte for byte, so a bad write fails loudly instead of shipping.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` and prints a short summary. For a
local smoke test, point the output somewhere writable:

```sh
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

Standard library only; Python 3.9+.

## License

MIT — see [LICENSE](LICENSE).
