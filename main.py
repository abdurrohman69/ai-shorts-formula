#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Prints exactly one line: a compact, repeatable formula for AI Shorts
(hook template, caption system, retention beat map, tool chain),
applied beat by beat to the example Short where the AI farmed
overnight -- except the 03:30 failure that cost real money.
"""

import os

# Champion after round 1 (rank 1659, 39.4%): exact money/time verdict,
# locked caption system, swap variables named, 280/280 chars.
LINE = (
    "0-2s 06:00 alarm+$26.12;'My AI farmed overnight—except 03:30.' "
    "Caps:1-word72pt ArialBlack center;yellow $/time,red fail."
    "2-8 claim02,8-14 swap-fail03:30,14-20 stake05,20-25 rehook net?,"
    "25s $22.02→alarm Tomorrow$500? Gen-4 9:16,11Labs1.05x,CapCut1080p/30."
    "Swap task/$/fail;lock rest."
)

print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE)
