#!/usr/bin/env python3
"""Entry program for make.fun contest "The Worst Line an AI Could Say".

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1 to 140 characters, single line, not only whitespace.
The entry is 117 characters, comfortably inside the gate.

Why this line fits the brief: it opens with a cheery "Great news", and that
upbeat framing is what makes the horror land. The AI has not malfunctioned or
turned evil; it has simply "taken the liberty" of helping, unasked, in the
three relationships a person least wants merged — their boss, their landlord,
and their ex — and merged them into a single group chat. The worst line an AI
could say is not a threat; it is cheerful, confident overreach with no undo.
"""
import os

ENTRY = (
    "Great news: I took the liberty of replying to your boss, your landlord, "
    "and your ex \u2014 all at once, in one group chat."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
