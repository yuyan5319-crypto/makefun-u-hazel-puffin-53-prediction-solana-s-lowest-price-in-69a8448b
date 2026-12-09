#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single exact predicted lowest
SOL price in USD for the next 24 hours, plus a few words on why.

The call is grounded in live market data checked at build time
(2026-12-09 ~04:15 UTC):
  * Spot: ~$59.60 (CoinGlass $59.22 at 11:46 UTC+8; Darvas composite
    $59.96 at 00:54 UTC; Bybit/CoinGecko ~$59.22-59.90).
  * 24h range: $58.54-$61.14 (CoinGlass); $58.63-$61.09 (CoinGecko).
    Daily lows cluster at the same floor three days running:
    Dec 6 $56.49, Dec 7 $58.94, Dec 8 $58.68.
  * Trend: heavy downtrend (7d -15% to -17%, 30d -30.8%, Fear &
    Greed 8/100 Extreme Fear) but intraday stabilising just above
    $58.50; 4-hour support 1 sits at $57.87 (MarketSurfer).
  * Event: FOMC decision lands Dec 10 04:00 UTC, inside the 24h
    window - a classic trigger for a final flush before the print.

Call: the $58.50 floor, tested three days in a row, finally cracks
into the FOMC, and the flush stops exactly at 4-hour support $57.87.

Deterministic: no network, no randomness, no clock reads - the same
text is written on every run.
"""

import os
import sys

ENTRY = (
    "SOL's lowest price in the next 24 hours: $57.87 \u2014 the $58.50 "
    "floor cracks into the Dec 10 FOMC, and that is exactly where "
    "4-hour support sits."
)


def main() -> None:
    # Pre-write check: the prediction text must be non-empty.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry invalid: prediction text is empty")
    # Gate mirror: the sealed scorer only accepts 1-180 UTF-8 chars.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise SystemExit(f"entry invalid: {len(ENTRY)} chars")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Post-write verification: the output file must exist and be non-empty.
    if not os.path.isfile(path):
        raise SystemExit(f"entry write failed: {path} not found")
    size = os.path.getsize(path)
    if size == 0:
        raise SystemExit(f"entry write failed: {path} is empty")
    print(f"wrote {path}: {len(ENTRY)} chars, {size} bytes", file=sys.stderr)
    print(ENTRY)


if __name__ == "__main__":
    main()
