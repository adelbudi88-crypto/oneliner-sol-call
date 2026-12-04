#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry v1.

Writes one Solana price call (English, 2 sentences) to /output/entry.txt.
Deterministic: no time, no randomness, no external input.

Recipe (dossier-sol-call-2026-12-04 §5, RULES.txt criteria in order):
  1. Concrete SOL price for tomorrow + thesis + named invalidation level.
  2. One specific number ($65.70), never a range.
  3. Real driver with numbers: overnight slide $69.76 -> $66.60 on lower
     highs, bounce stalled at $69.90 under the $70 shelf, price sitting on
     the 24h midpoint $66.48.
  4. Invalidation at a checkable price: hourly close above $67.25
     (24h 0.618 retracement).
  5. Clear, 2 sentences.

Live SOL at build (4 Dec ~16:53 WIB, CoinGecko, 2 checks):
  spot $66.60-66.63, 24h range $63.20-$69.76.
  Fib 24h: 0.236 $64.75 | 0.382 $65.71 | 0.5 $66.48 | 0.618 $67.25.
  Contingency NOT triggered: spot between $65.70 and $67.25, so the fade
  thesis stands (target $65.70, invalidation $67.25).

Final: 2 sentences, 230-270 characters, target 5 Dec 21:00 WIB.
"""

import os

CALL = (
    "SOL $65.70 at 21:00 WIB 5 Dec. "
    "SOL slid $69.76 to $66.60 overnight on lower highs and the bounce "
    "stalled at $69.90 under the $70 shelf, so the fade hits $65.70, the "
    "0.382 retracement of $63.20-$69.76; wrong if an hourly close "
    "tops $67.25, the 0.618 retracement."
)

# Gate: 1-300 characters (RULES.txt, sealed scorer).
assert 1 <= len(CALL) <= 300, "entry must be 1-300 characters"
# Dossier target: 230-270 characters, 2 sentences.
assert 230 <= len(CALL) <= 270, "entry must be 230-270 characters"
assert CALL.count(". ") == 1 and CALL.endswith("."), "entry must be exactly 2 sentences"
# One specific number only: the only hyphen is the fib range cited as math.
assert CALL.count("-") == 1, "no price range as forecast"
assert "could" not in CALL and "maybe" not in CALL and "might" not in CALL
assert "likely" not in CALL and "around" not in CALL and "~" not in CALL
# Target date must be 5 Dec, never 6 Dec.
assert "5 Dec" in CALL, "target must be 5 Dec"
assert "6 Dec" not in CALL, "never target 6 Dec"
# Target and invalidation must be present.
assert "$65.70" in CALL, "target $65.70 must be present"
assert "$67.25" in CALL, "invalidation $67.25 must be present"
# No meta text to the judge.
assert "judge" not in CALL.lower(), "no meta text to the judge"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CALL)

print(f"wrote entry.txt: {len(CALL)} chars")
