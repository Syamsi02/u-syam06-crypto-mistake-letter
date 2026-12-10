#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake.

Stdlib only. Writes the letter to /output/entry.txt.
"""

import os

LETTER = (
    "Hey.\n"
    "\n"
    "I know how this feels -- that hollow drop in your stomach, replaying "
    "every click, the voice saying you should've known. I've been "
    "there. The money stings, but the shame stings worse, and it's lying.\n"
    "\n"
    "Here's the one thing I wish someone had told me: a mistake only becomes "
    "tuition if you keep the receipt. Write down what happened -- "
    "what you clicked, what you believed, what you missed -- while "
    "raw. Not to punish yourself, so the next version of you doesn't "
    "pay twice.\n"
    "\n"
    "You didn't lose your judgment. You lost money, and money comes back. "
    "What stays is the one who got up and kept going.\n"
    "\n"
    "You're still here. That's the plan. Hold on to that.\n"
)


def main() -> None:
    text = LETTER
    if not (1 <= len(text) <= 700):
        raise SystemExit(f"letter is {len(text)} chars, must be 1-700")
    if not text.strip():
        raise SystemExit("letter is blank")
    text.encode("utf-8")  # gate: must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
