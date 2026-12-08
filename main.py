#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Prints exactly one line: a compact, repeatable formula for AI Shorts
(hook template, caption system, retention beat map, tool chain),
applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".
"""

import os

LINE = (
    "0-2s: 06:00 alarm, balance up - 'My AI farmed overnight?' "
    "Word-by-word bold-yellow center captions, highlight $/times. "
    "02:00/03:30/05:00, fail 20s, payoff+next Q 28s. "
    "ChatGPT+ElevenLabs+CapCut 9:16."
)

print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE)
