#!/usr/bin/env python3
"""One Emoji for the Market Today.

The brief: exactly one emoji, no words, the funniest and sharpest read
on the market today. The judge weighs, in order: one emoji only about
the market today; the funniest read; the sharpest read (true, not a
vague mood); legible at a glance with no caption; picked for today
rather than any day.

Today is a crash day: bitcoin down about 17% in 24 hours to near
$41,500, roughly $3.8B liquidated, the Fear & Greed index at 8
(extreme fear), the Nasdaq down 2.4% and chip stocks down over 6%.
So the pick has to read as pain, not as a quiet weekend.

Candidate shortlist, scored against the brief:
- melting face: portfolio evaporating; funny and legible, but the
  most obvious pain emoji, so in a field of hundreds many entries
  will be byte-identical to it and share one rate.
- clown face / chart down / bear / blood drop: generic, near-certain
  duplicates.
- kitchen knife: "catching a falling knife" is sharp and true today,
  but only moderately funny and needs the idiom to land.
- tombstone / white flag: deadpan capitulation, legible, less funny
  than a face.
- peeking face: checking the portfolio through your fingers on an
  extreme-fear day; funny, sharp, legible at a glance, and far less
  likely to be duplicated than the melting face.

Revision 1: the first draft used the melting face, and it works, but
byte-identical entries share one rate with later copies placed below
earlier ones, so the most obvious pain emoji is a trap in a field of
hundreds. The peeking face keeps the laugh and the legibility, tells
today's exact story (extreme fear, checking the damage through your
fingers), and is far less likely to be duplicated. The smiling face
with a tear was the runner-up: deadpan "down 30%, it's fine", but it
reads as coping rather than as today's forced-selling panic, so it
loses on sharpness.
"""

import os
from pathlib import Path

EMOJI = "\U0001FAE3"  # face with peeking eye


def main() -> None:
    # The brief is exact: one emoji and nothing else, one line. Guard
    # the format here so no stray character can ever slip into the
    # entry: a single code point, no words, one trailing newline.
    assert len(EMOJI) == 1 and not EMOJI.isspace()
    entry = EMOJI + "\n"
    assert entry.count("\n") == 1 and len(entry.strip()) == 1

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
