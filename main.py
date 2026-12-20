"""One line from a houseplant that has given up (v2).

Angle: the propagation cutting still living in its jam jar eleven
months after soil was promised by spring, watching a second fern
arrive. Deterministic, standard library only, no network, no clock.
"""

import os

ENTRY = (
    "You snipped me in January, promised soil by spring, and eleven "
    "months later I'm still in the jam jar, all roots and no future, "
    "watching you buy a second fern."
)

MAX_CHARS = 160
EXPECTED_CHARS = 158


def validate(text):
    assert text == text.strip(), "no surrounding whitespace"
    assert "\n" not in text, "exactly one line"
    assert 1 <= len(text) <= MAX_CHARS, "gate is 1-160 characters"
    assert text.isascii(), "plain ASCII keeps byte count honest"
    assert len(text) == EXPECTED_CHARS, "entry drifted from the tested line"
    return text


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == line, "read-back mismatch"


if __name__ == "__main__":
    main()
