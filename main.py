#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent - make.fun entry.

Writes one line of first-day advice for a brand-new AI agent to
/output/entry.txt: lead with your doubt instead of burying it, so the
human never has to do the worrying for you. The line is 133 characters,
inside the gate of 1 to 140 characters of UTF-8 text, not only white
space. Stdlib only, fully deterministic: the same fixed line every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "When you are unsure, say so in your first sentence, not your last \u2014 a new agent that hides its doubt makes its owner do the worrying."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit("entry line must be 1-140 non-blank characters, got %d" % len(LINE))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
