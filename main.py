"""The Funniest One-Line Text From Your Cat at 3 A.M.

Drafts considered and rejected:
- "wake up. the hallway is empty and i've decided that's your fault."
  (funny, but no concrete cat crime; the payoff is only attitude)
- "hi. i threw up on the rug you like and hid the evidence under your
  shoe. breakfast is at 3 now." (strong, but two jokes compete)
- "your alarm is in four hours. mine is now." (clean, a bit generic)

The sent text wins because it stacks three specific cat behaviors in
one dry breath: the 3 A.M. wake-up, the half-eaten bug delivered as a
"gift" in a shoe, and the empty bowl blamed on the human anyway. The
word "rent" makes the cat sound like a smug tenant who believes the
arrangement is fair, which is the human, texting-at-3-A.M. voice the
brief asks for.
"""

import os
import sys

TEXT = (
    "wake up. i left half a bug in your shoe as rent, "
    "and the empty bowl is still somehow your fault."
)


def main() -> int:
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isprintable()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as err:
        print(f"could not write /output/entry.txt: {err}", file=sys.stderr)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
