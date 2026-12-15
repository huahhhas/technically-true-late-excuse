"""Technically True — The Late Excuse.

The joke is a loop: the speaker blames a stranger who trapped him at his
own front door for twenty minutes, then admits the stranger was himself,
practising this very excuse out loud. Every word is technically true —
he really was delayed by a man talking at the door, and he really would
not take the hint — which is what makes the confession funnier than a lie.
"""

import os

ENTRY = (
    "Sorry I'm late — a man kept me talking at my front door for twenty "
    "minutes and would not take the hint. It was me, rehearsing this "
    "excuse out loud."
)


# The entry text is kept verbatim across revisions: the twist only lands
# if "a man" stays ambiguous until the final reveal ("It was me").
def main():
    """Write the excuse to /output/entry.txt (one line, trailing newline)."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
