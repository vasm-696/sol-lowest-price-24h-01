#!/usr/bin/env python3
"""make.fun entry: Solana's lowest price in the next 24 hours.

The call is fixed at build time from live Binance spot data fetched
2026-12-09 ~10:00 CST (SOLUSDT):
  - last price $60.00, 24h change +1.52%
  - 24h range $58.58 - $61.16
  - the $58.58 low was tested twice on the day's heaviest hourly volume
    (236k and 207k SOL) and held, then price ran to $61.16 and drifted
    back toward $60.00
  - last-24h hourly closes: min $58.77 / max $60.71

Read: buyers defended $58.58 twice, but the rejection at $61.16 leaves
the tape heavy, so the next 24h dips just far enough to sweep the
liquidity sitting under that double-tested low before buyers step back
in. One number, one reason, no hedge.

The grader runs this program in a sandbox with no network, so the
prediction is baked in here; nothing is fetched at run time.
"""

import os

# The entry: one line, one exact price, one concrete reason.
# Keep the price and the reason as separate named constants so each
# can be reviewed (and, in a future entry, updated) on its own, then
# assemble the single prediction line from them.
PREDICTED_LOW = "$58.35"
REASON = (
    "liquidity sweep just under the double-tested "
    "$58.58 24h low, then buyers step back in."
)
PREDICTION = f"{PREDICTED_LOW}: {REASON}"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    print(PREDICTION)


if __name__ == "__main__":
    main()
