# SPDX-License-Identifier: MIT
"""Write the funniest one-line bathroom-mirror note (<=140 chars)."""
import os

# Why this line, after v1 ranked #1,757 of 5,510 at 120 chars:
# a mirror note lives above a sink, so the joke should too. Loading
# someone's toothpaste is the smallest possible act of love -- too
# small to announce, exactly small enough to leave on a mirror.
# The exact time makes it a scene, not a sentiment, and the flat
# tag admits the note-writer knows how tiny the gesture is.
# Revision: three short parallel beats (toothbrush, mirror, liking)
# read at a glance through steam; "already" and "Yes" were padding,
# and the steamed mirror ties the note to the glass it is stuck on.
LINE = "6:40am: toothbrush loaded, mirror steamed, still like you."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {out}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
