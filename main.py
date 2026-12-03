#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow - make.fun bounty entry.

Writes one short BTC price forecast for the close of December 6, 2026
(the day after entries close on December 5) to /output/entry.txt.

Forecast basis (checked Dec 3, 2026 ~20:30 Dhaka): BTC crashed ~11% today
to ~$52,800 (from ~$59,470 open, day low ~$50,855) on NSA/Cloudflare
cryptography warnings and Fed December-9 rate uncertainty. A fall that
sharp leaves the market deeply oversold, so dip-buyers should lift it
part-way back by the Dec 6 close - but extreme fear caps the bounce well
below $59,000. Call: $54,800, a partial rebound, not a full recovery.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $54,800. After today's 11% crash to "
    "~$52,800 on NSA/Cloudflare cryptography warnings and Fed uncertainty, "
    "the market is deeply oversold, so dip-buyers should lift it part-way "
    "back - but extreme fear caps the bounce well below $59,000."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)}-char forecast to /output/entry.txt")


if __name__ == "__main__":
    main()
