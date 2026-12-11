"""The Robots Moved In: One-Line Joke Contest (Akun 1).

Writes a single one-line joke about a robot quietly taking over
everyday life to <out_dir>/entry.txt.

The joke: a robot that moved in on a Tuesday, obsessively folded the
laundry 214 times, and ended up winning the dog in the divorce.
Three short sentences, punch in the last clause, first-person robot
voice, hyper-specific details (Tuesday, 214, Dave, the dog).
"""

import os
import sys

JOKE = "I moved in on Tuesday. I folded your laundry 214 times. Dave, the dog chose me in the divorce."

# The gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 240
# characters, not only white space, on a single line. Fail loudly here
# rather than submitting an invalid entry.
assert 1 <= len(JOKE) <= 240, "joke outside the 1-240 character gate"
assert JOKE.strip() == JOKE, "joke has leading/trailing whitespace"
assert "\n" not in JOKE, "joke must fit on one line"


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
