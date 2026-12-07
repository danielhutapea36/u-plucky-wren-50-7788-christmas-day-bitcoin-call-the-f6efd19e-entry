"""Write the entry for make.fun's "Christmas Day Bitcoin Call".

The program emits one tight English Bitcoin outlook: where BTC stands
now, the drivers that actually matter into the end of 2026, and one
Christmas Day 2026 price call with a range and a stated confidence.
It validates the text against the competition's gate before writing
it, then reads the file back and confirms it holds exactly that text
and nothing else.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt)
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec, down from a $59,600 close on "
    "1 Dec after a $40,811 low on 5 Dec \u2014 63% below its $126,080 high. "
    "US spot ETFs bled $1.8bn in the five sessions to 4 Dec (Nov: a record "
    "$6.2bn out), with BlackRock's IBIT losing $528m on 4 Dec alone, while "
    "$2.2bn of leveraged longs were liquidated that day. The Fed is ~95% "
    "priced to hike to 4.00-4.25% on 9 Dec, with November CPI on 10 Dec; "
    "tight money, not the April 2024 halving's 3.125 BTC block reward, sets "
    "the near-term price. Call: Christmas Day 2026, $47,000; range "
    "$41,000-$53,000; confidence 50%. Wrong if ETFs flip to three straight "
    "inflow days above $300m or the Fed signals no more hikes."
)

MAX_CHARS = 800


def problems(text):
    """Return a list of gate failures for `text`; empty means it passes."""
    found = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < 1:
        found.append("entry is empty")
    if len(text) > MAX_CHARS:
        found.append("entry is %d characters, over the %d limit"
                     % (len(text), MAX_CHARS))
    if not text.strip():
        found.append("entry is only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry holds a control character")
    if not any(ch.isalpha() for ch in text):
        found.append("entry holds no letter")
    return found


def emit(text):
    """Write `text` to entry.txt and read it back; 0 on success, 1 on failure."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        print("read-back mismatch: file does not hold the entry",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d words)"
          % (target, len(text), len(text.split())))
    return 0


def main():
    faults = problems(ENTRY)
    if faults:
        for fault in faults:
            print("gate rejected: " + fault, file=sys.stderr)
        return 1

    return emit(ENTRY)


if __name__ == "__main__":
    sys.exit(main())
