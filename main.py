"""Washing machine sock excuse entry.

Writes one first-person line (160 characters or fewer) to
/output/entry.txt, falling back to ./entry.txt when /output is absent
so the entry can be tested locally.
"""

import os

LINE = (
    "I ate the left argyle sock, not the right: you called three hoodies "
    "delicates, slammed my door, so I promoted it to lint and left its twin to grieve."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    assert not (text.startswith('"') and text.endswith('"'))
    assert text.startswith("I "), "excuse must be in the machine's first-person voice"
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
