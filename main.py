#!/usr/bin/env python3
"""Best AI Shorts Formula — make.fun entry.

Writes the reusable formula (<=280 chars) to /output/entry.txt.
The full formula lives in README.md; this program outputs its compact form.
"""

import os

ENTRY = (
    "LOCK-HOOK-CAPTION: 0-2s paradox hook + receipt "
    "('My AI farmed while I slept - proof at 0:08'). "
    "2-8s proof, 8-20s 3-step loop, 20-28s twist, 28-30s CTA. "
    "Captions: 2-4 words/line, keyword yellow, 0.4s cuts. "
    "Re-hook every 6s. Tools: LLM script>TTS>CapCut caps>beat-cut>A/B hooks."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
