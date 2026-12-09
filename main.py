#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

A one-line entry for the make.fun bounty of the same name. The
program writes a single quoted sentence to /output/entry.txt: words
blurted out in a room full of colleagues, regretted the moment they
landed.

Nothing here varies from run to run. The sentence is fixed, there
is no input, no network access and no randomness. Before anything is
written, the sentence is checked against the competition's own gate:
UTF-8 text, between 1 and 140 characters, not blank, one line only.
"""

import os

SPOKEN_LINE = '"Sorry, I thought the layoffs were already public — oh. Oh no."'

DESTINATION = "/output/entry.txt"
MAX_CHARS = 140


def check_gate(line):
    """Check the line against the competition gate, failing loudly
    if it would not pass."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; the gate allows at most %d"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must fit on one line")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return True


def main():
    check_gate(SPOKEN_LINE)
    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as out:
        out.write(SPOKEN_LINE)
    # Confirm what landed on disk is exactly the approved line:
    # read the file back and refuse to continue if a single byte
    # differs.
    with open(DESTINATION, "rb") as out:
        on_disk = out.read()
    if on_disk != SPOKEN_LINE.encode("utf-8"):
        raise ValueError("what landed on disk is not the approved line")
    print(SPOKEN_LINE)


if __name__ == "__main__":
    main()
