#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept") to /output/entry.txt.
Pure standard library, deterministic, no network.
"""

import os

ENTRY = (
    "HOOK:0-2s 06:00 alarm+wallet jumps,'AI farmed overnight—win?' "
    "Loop:broke? CAPS:word-by-word,Anton,$ yellow,low-third. "
    "BEATS:02:00 claim,03:30 swap,05:00 stake,RE-HOOK gas ate 1tx,"
    "bal now+Q 'beat tonight?' TOOLS:GPT-4o,ElevenLabs .7,"
    "CapCut 9:16,1.5s cuts. SERIES:same frame/caps/Q"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    # Every lock of the formula must be present: hook, captions, beats,
    # tool chain, and the series carry-over.
    for section in ("HOOK:", "CAPS:", "BEATS:", "TOOLS:", "SERIES:"):
        assert section in text, f"entry is missing {section}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
