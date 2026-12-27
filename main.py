"""Typing dots, then nothing: one line about the message that never came.

The dots quit mid-conversation, so dinner goes ahead standing up:
soup, spoon still in hand, served by a waiter whose only table
walked out. This program writes that single line to
/output/entry.txt on every run, byte for byte, after checking it
fits the 140-character gate.
"""

import os

LINE = (
    "The dots quit, so I ate soup standing up, spoon still in hand, "
    "like a waiter whose only table had walked out."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
