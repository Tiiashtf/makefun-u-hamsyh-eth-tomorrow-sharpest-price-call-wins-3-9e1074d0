#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

A deterministic program that writes one short ETH forecast for the next
day to /output/entry.txt: a price call, the thesis behind it, and a
checkable invalidation level.

Market context (fresh at build time, 2026-12-05 ~21:00 UTC / 2026-12-06
04:00 WIB, Binance ETH/USDT):
  - Price ~$1,321, down ~14% on the day (open $1,538, high $1,544,
    low $1,243); Dec 4 close $1,414.
  - Record $3.76B of crypto positions liquidated on Dec 4.
  - US spot ETH ETFs: net -$155.3M on Dec 3, outflows slowing.
  - Whale "7 Siblings" bought 14,056 ETH near $1,423 on Dec 5.
  - ETH -42% over 30 days, lowest since Jan 2023 at the $1,243 low.

Thesis: a -14% capitulation day driven by a liquidation cascade flushes
forced sellers; the marginal seller is spent, dip buyers are already
visible, and $1,300 holds as round-number support. The path of least
resistance is a relief bounce back toward the Dec 4 close, not a fresh
leg down. Invalidation: a daily close below $1,300 breaks the low and
says sellers still control the tape.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 600

CALL = "ETH bounces to $1,400-$1,450 tomorrow, closing near $1,420."

THESIS = (
    "Friday's $3.76B liquidation cascade flushed sellers: ETH fell "
    "14% to a $1,243 washout low, its lowest since Jan 2023. "
    "Capitulation this violent rarely extends - the marginal "
    "seller is spent, and dip buyers are already visible (a whale "
    "bought 14,056 ETH near $1,423). With $1,300 holding as support "
    "and ETF outflows slowing, the path of least resistance is a "
    "relief rally back toward the Dec 4 close of $1,414."
)

INVALIDATION = (
    "Wrong if: ETH closes the day below $1,300 - that breaks the low and "
    "says sellers still control it."
)


def build_forecast() -> str:
    """Assemble the single forecast text, one clear view, no hedging."""
    return "Call: " + CALL + "\n\nThesis: " + THESIS + "\n\n" + INVALIDATION + "\n"


def main() -> int:
    text = build_forecast()
    chars = len(text)
    if not (1 <= chars <= MAX_CHARS):
        print(f"forecast is {chars} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate requires UTF-8 text
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Write the file only; never delete the output directory itself.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"--- wrote {OUTPUT_PATH} ({chars} chars) ---")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
