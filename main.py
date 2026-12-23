"""Washing machine sock excuse entry.

Writes one first-person line (160 characters or fewer) to
/output/entry.txt, falling back to ./entry.txt when /output is absent
so the entry can be tested locally.
"""

import os

LINE = (
    "I ate your left grey sock because you ran me at 2 a.m. on quick wash "
    "with a duvet and two pairs of jeans, then acted surprised I needed a snack."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
