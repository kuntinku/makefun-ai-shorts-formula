#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention — make.fun entry.

Writes one compact, repeatable formula for AI Shorts (60s or under) to
/output/entry.txt: a hook template for the first two seconds, a caption
system, a second-by-second retention beat map and a tool chain, applied
beat by beat to the example Short "I Let My AI Farm a Testnet While I
Slept" (alarm 06:00, balance moved overnight; agent at 02:00/03:30/05:00;
one thing that went wrong; balance now + tomorrow's question), ending
with how the three locks carry from one Short to the next.
"""

import os

ENTRY = (
    "0-2s: alarm 6:00, balance up; VO 'My AI earned while I slept, "
    "receipt in.' CAP: word-by-word white, yellow $/times, low. "
    "BEATS: 0-5 alarm, 5-15 agent 02:00/03:30/05:00, 15-22 the fail, "
    "22-30 balance, 'tomorrow: twice?' TOOLS: GPT-4o/ElevenLabs/CapCut "
    "9:16/30fps. Locks repeat."
)

# The competition gates entry.txt at 1-280 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    # One line only: an embedded newline would break the single-line gate
    # even if the character count still fit.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
