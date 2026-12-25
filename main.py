"""The 2 AM Fridge Excuse, second telling.

The fridge reports who came by, then what it said to him, and only then that it
opened the door. Each beat is kept apart so the order can be checked before the
line is written.
"""

import os
import sys

CHARACTER_CAP = 100
WORD_CAP = 14  # "under 15 words"

VISITOR = "The raccoon wore your bathrobe."
GREETING = "I said, 'Rough night, Dave?'"
CONFESSION = "and opened up."


def tell():
    return " ".join((VISITOR, GREETING, CONFESSION))


def problems(line):
    found = []
    if not line.isprintable():
        found.append("a control character")
    if len(line) > CHARACTER_CAP:
        found.append(f"{len(line)} characters, {CHARACTER_CAP} allowed")
    words = len(line.split())
    if words > WORD_CAP:
        found.append(f"{words} words, {WORD_CAP} allowed")
    # The joke needs the raccoon seen first and the wrong name said second.
    raccoon, dave = line.find("raccoon"), line.find("Dave")
    if not 0 <= raccoon < dave:
        found.append("the raccoon has to come in before the fridge greets Dave")
    if not line.endswith(CONFESSION):
        found.append("the open door is not the last thing admitted")
    return found


def main():
    line = tell()
    found = problems(line)
    if found:
        sys.exit("not served: " + "; ".join(found))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as out:
        out.write(line.encode("utf-8"))
    print(f"fridge, 2 AM: {line}")


if __name__ == "__main__":
    main()
