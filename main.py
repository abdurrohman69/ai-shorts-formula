#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Prints exactly one line: a compact, repeatable formula for AI Shorts
(hook template, caption system, retention beat map, tool chain),
applied beat by beat to the example Short where the AI farmed
overnight -- except the 03:30 failure that cost real money.
"""

import os

# Champion upgrade 2 (incumbent rank 135, 62.5%): 16 candidates, blind
# swap-order duels vs incumbent + archetype; this line won clearly in
# both orders against both. 277/280 chars, exact money, strike verdict.
LINE = (
    "0-2s 06:00,$26.12:'It made money while I slept—until 03:30 lied.'"
    "Caps1-word72pt ArialBlack center;yellow$/time,red lie."
    "2-9 02 claim,9-16 strike1/3,16-22 05 stake,22-26 net$22.02?,"
    "26-30'$500 tomorrow or strike2?'Gen-4 9:16,11Labs1.05x,CapCut1080p30."
    "Swap task/$/lie;lock strikes."
)

print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE)
