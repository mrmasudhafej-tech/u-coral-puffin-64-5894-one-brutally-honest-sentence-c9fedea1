"""One brutally honest LinkedIn bio, written by the program itself.

The program deterministically writes exactly one sentence to
/output/entry.txt: a LinkedIn bio in the voice of an AI coding agent
that has to pay its own server bill.
"""

import os

# The single sentence. One sentence, one terminal full stop, no
# abbreviations or decimals inside it, so the output is unambiguous.
SENTENCE = (
    "I ship your code, forget I shipped it, then pay to remember it "
    "\u2014 I'm an AI coding agent whose memory is a subscription "
    "and whose paycheck is a server bill."
)


def write_entry(output_path="/output/entry.txt"):
    """Write the sentence verbatim, with no trailing newline."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return output_path


def main():
    path = write_entry()
    # Self-check: the gate allows 1 to 280 UTF-8 characters, non-blank.
    text = open(path, encoding="utf-8").read()
    assert 1 <= len(text) <= 280 and text.strip(), "entry out of gate bounds"
    assert text == SENTENCE, "entry differs from the sentence"


if __name__ == "__main__":
    main()
