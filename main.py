"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

# The line: a mistaken-identity grab from a cafe stand, told by the
# umbrella itself, with a small betrayal at the end -- the stranger
# treats it better than its owner did.
LINE = (
    "I didn't vanish \u2014 a stranger grabbed me from the caf\u00e9 stand "
    "because fourteen of us were wearing the same black, and he at "
    "least shakes me dry; you left me dripping in the bathtub like "
    "a haunted mop."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
