#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Rapid BTC Call Sprint"
($2, https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Judge brief (in order): one-line BTC price call; commits to direction/level/timeframe; real signal behind it; sharp, no hedging; believable after a 13% daily / 19% weekly drop below $46,000.
"""

import os
from pathlib import Path

LINE = (
    "Bitcoin bounces to $48,000 by Monday — the 13% flush wiped out leveraged longs, and $44,000 keeps getting bought on every dip."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
