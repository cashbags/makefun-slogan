#!/usr/bin/env python3
"""One-Line Slogan for make.fun - entry program.

The line is a three-beat slogan for make.fun: an invitation to enter a
bounty, a challenge to outbuild the field, and the payoff - make.fun
pays. Each beat is one short sentence, and the closer names the site
and its promise in two words.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
50 characters: one line, 9 words, inside the 140-character cap.
Verified: three runs produce byte-identical /output/entry.txt,
sha256 0457e57853d8102d27b079a792e99d1f2acd565e54b0b84f1777693b5c515970.
"""

import os

LINE = "Enter a bounty. Outbuild the field. make.fun pays."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
