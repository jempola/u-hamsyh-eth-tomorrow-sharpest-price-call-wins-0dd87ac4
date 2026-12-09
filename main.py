"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH call for the next trading day to
``/output/entry.txt``: one direction, one checkable catalyst, and one
exact invalidation price. Python 3 standard library only; no network,
no input files, fully deterministic.
"""

import os

# The call, built from the live picture on 9 Dec 2026: ETH closed 8 Dec at
# $1,435 after a weekend crash to ~$1,243 and a rebound that stalled below
# the $1,500 resistance, while spot ETH ETFs logged a 15th straight session
# of outflows. The Fed announces its rate decision on 9 Dec, the fresh,
# checkable catalyst for the next trading day.
CALL = (
    "ETH drops below $1,350 tomorrow after the Fed's December 9 rate "
    "decision disappoints risk markets; wrong if ETH closes above $1,500."
)


def main():
    # Local gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1-240 characters, so refuse to write a call that would fail it.
    if not 1 <= len(CALL) <= 240:
        raise ValueError(f"call is {len(CALL)} chars, outside the 1-240 gate")
    if "$1,500" not in CALL or "$1,350" not in CALL:
        raise ValueError("call must name both its target and its invalidation price")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
