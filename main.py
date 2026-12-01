"""Last Words at 1 Percent -- make.fun program/v1 entry.

The program writes exactly one text to /output/entry.txt: the last words
of a phone whose battery has reached 1%. The gate accepts UTF-8 text of
1 to 200 characters that is not only white space, and the judge compares
the lines head to head for the biggest laugh.

The line is built around a true dying-battery detail -- Battery Saver
dimming the screen and closing background apps -- and lands on the phone
realising that the funeral it just sat through was only its own settings
menu. The "At 1%" opening anchors the farewell to the moment the power
runs out, in the phone's own first-person voice.
"""

import os

# The farewell itself: one line, under the 200-character gate.
LINE = (
    "At 1%, Battery Saver dimmed my screen and closed my apps. "
    "I attended my own funeral \u2014 it was just settings."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(text):
    """Return True when text satisfies the gate's shape rules."""
    if not text.strip():
        return False
    if not 1 <= len(text) <= 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return True


def main():
    if not check_line(LINE):
        raise ValueError("entry line does not satisfy the gate rules")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
