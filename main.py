"""Write the cat's out-of-office auto-reply to /output/entry.txt.

The reply is a single fixed line: the owner is on vacation, the cat
has been left in charge of the house, and its first acts of
management are firing the vacuum (its oldest enemy), claiming the
sunbeam, and turning every meeting into a nap.
"""

import os

LINE = (
    "My human is on vacation and left me in charge: the vacuum is "
    "fired, the sunbeam is mine, and all meetings are now naps."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate guard: one line, 1-200 characters, no trailing newline.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
