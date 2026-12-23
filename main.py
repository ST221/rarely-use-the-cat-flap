"""The 2 AM Fridge Excuse.

The fridge blames its owner first and works out who it really saw second. The
line is refused if it outgrows the contest's caps or gives the visitor away
before the last words.
"""

import os
import sys

MOST_CHARACTERS = 100
MOST_WORDS = 14  # the contest asks for under 15

ACCUSATION = "My camera said it was you."
CORRECTION = "In hindsight, you rarely use the cat flap."
REVEAL = "cat flap."


def faults(line):
    """Everything wrong with the line, as short phrases."""
    if not line.isprintable():  # also catches a trailing newline or a tab
        yield "not one plain line"
    if "cat" in ACCUSATION.lower():
        yield "the first sentence names the visitor"
    if len(line) > MOST_CHARACTERS:
        yield f"{len(line)} characters"
    if len(line.split()) > MOST_WORDS:
        yield f"{len(line.split())} words"
    if line.find(REVEAL) != len(line) - len(REVEAL):
        yield "the cat flap is not the ending"


def main():
    line = f"{ACCUSATION} {CORRECTION}"
    wrong = list(faults(line))
    if wrong:
        sys.exit("the fridge has nothing to say: " + ", ".join(wrong))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as out:
        out.write(line.encode("utf-8"))
    print(f"[fridge, 2:00 AM] {line}")


if __name__ == "__main__":
    main()
