"""Your Pillow Texts You at Midnight — one funny line, at most 140 characters.

The pillow reports what Maya mumbled into it at 11:57 — her PIN twice, her
ex's name once — then drooled on the evidence. It kept quiet; the mattress
took notes. One incident, exact time and counts, named owner, pillow POV,
four-word consequence to close.

Python 3 standard library only. Fully deterministic, no network.
"""

import os

LINE = (
    "Maya, at 11:57 you mumbled your PIN twice, your ex's name once, "
    "then drooled on the evidence. I kept quiet. The mattress took notes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate self-check: UTF-8 text, 1 to 140 characters, a single line,
    # ending with a period, and not only whitespace.
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "line must be a single line"
    assert text.endswith("."), "line must end with a period"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
