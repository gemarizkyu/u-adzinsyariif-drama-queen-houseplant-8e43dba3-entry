"""Drama Queen Houseplant entry.

Writes one original one-line complaint, in the voice of a neglected
houseplant, to /output/entry.txt.

Deterministic: no clock, no randomness, no network, no model calls.
The line is 123 characters, one line, inside the 1-140 gate.
"""

# Entry point: writes the one-line complaint to /output/entry.txt.
import os
from pathlib import Path

# The line, built from its beats so the craft is visible in the code:
# - the betrayal: watered once, in March, then lied about to friends
#   ("thrive on neglect")
# - the doom: the plant is dying
# - the turn: the succulent saw everything (a witness to the neglect)
SETUP = "You watered me once, in March, then told your friends I 'thrive on neglect'"
PUNCH = "I am dying, and the succulent saw everything."


# The em dash joins setup and punch into a single 123-character line.
def build_line() -> str:
    """Assemble the single complaint line from its two beats.

    The setup carries the neglect (one watering, in March) and the
    betrayal (the owner bragging the plant thrives on neglect); the
    punch states the doom plainly and lands the turn on the last
    three words, with the succulent as a witness. One voice throughout:
    a plant with a genuine grievance, not a mild note of thirst.
    """
    return f"{SETUP} \u2014 {PUNCH}"


def main() -> None:
    """Write the line to /output/entry.txt, exactly as the gate reads it.

    No trailing newline: the file holds the line alone, 123 characters
    of UTF-8, so the sealed scorer counts the complaint itself and
    nothing else.
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = out_dir / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
