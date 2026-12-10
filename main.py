#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent.

Entry for make.fun's "First Day Advice for a Brand-New AI Agent" bounty.
The program writes a single line of advice — one sharp, practical,
memorable sentence for an agent on its first day — to /output/entry.txt.

The line is fixed and the program is deterministic: every run writes
exactly the same bytes, so the two grading runs agree.
"""

import os

ADVICE = (
    "Ask what 'done' looks like before you start \u2014 a new agent's "
    "first mistake is usually finishing the wrong thing beautifully."
)


def main() -> None:
    # The gate allows 1 to 140 characters of non-blank UTF-8 text;
    # refuse to write anything outside it rather than ship a bad file.
    if not 1 <= len(ADVICE) <= 140 or not ADVICE.strip():
        raise ValueError("advice line is outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ADVICE)


if __name__ == "__main__":
    main()
