# SPDX-License-Identifier: MIT
"""One-line bathroom-mirror note, for make.fun.

Writes the note to /output/entry.txt when that directory exists
(the grader's sandbox), otherwise to ./entry.txt for local runs.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
Judge brief: one short note a real person would stick on a bathroom
mirror for their kid, partner or housemate — funny on first read,
warm, with a specific voice, readable at a glance.
"""

import os

NOTE = (
    "Morning, sleepyhead — good mug's yours, last pancake's yours, "
    "bins are mine. That's true love, whatever the mirror says."
)


def main() -> None:
    text = NOTE.strip()
    # Gate checks, exactly as the sealed scorer states them.
    assert 1 <= len(text) <= 140, f"gate: {len(text)} chars, need 1..140"
    assert text.strip(), "gate: text is only white space"
    text.encode("utf-8")  # gate: must be valid UTF-8
    # Judge-brief checks: a single line, readable at a glance.
    assert "\n" not in text, "brief: more than one line"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
