#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Entry for the make.fun bounty
https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4

The program's output is exactly one sentence: an exact SOL/USD price
call for tomorrow (Thursday, Dec 10, 2026) plus the single catalyst
behind it. Per the bounty's sealed rules the sentence is at most 160
characters, and the program writes it to /output/entry.txt -- the file
the judge compares -- as well as printing it to stdout.

The call was written on Wed Dec 9, 2026, from that day's market data:
SOL was trading around $62.50, up about 6% on the day, rebounding
from the $52 low hit on Fri Dec 4 during the quantum-scare selloff
(NSA/CISA joint advisory Dec 1-3). Re-checked late Wed Dec 9 (23:37
WIB): SOL $62.49-62.77, day high $63.27, still up about 6% -- the $64
call still sits just under the $65 resistance. Solana's answer to
the scare is a dated fix: post-quantum asset protection on mainnet
by March 31, 2027.
The selloff washed SOL perpetual open interest from roughly $7B in
October to $3.2B, with funding neutral, so there are no crowded longs
overhead. Resistance sits at $65; the call puts the close just under
it at $64.

Standard library only. No network access, no randomness -- output is
deterministic.
"""

import os

CALL = (
    "SOL closes Thursday, Dec 10, at $64, holding its rebound from the "
    "$52 low \u2014 quantum scare now has a dated fix: Solana's March 31, "
    "2027 post-quantum deadline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
