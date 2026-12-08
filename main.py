#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes a single line of advice for someone starting over to /output/entry.txt.

Drafting notes (revision pass, against the judge's five criteria, in order:
actionable today, warmth, specific true insight, freshness, craft):

Candidate 1: "Tonight, wash one dish, answer one email, make one call —
starting over is just the next small thing, done kindly."
  Critique: three concrete actions, warm, doable tonight. But the insight
  ("the next small thing") is a little flat, and "starting over" states the
  topic instead of showing it.

Candidate 2: "Before bed tonight, tidy one drawer and text one friend —
a fresh start is just one small kindness to your future self."
  Critique: two vivid, specific, doable-tonight actions; warm and kind in
  tone; the insight (a fresh start = a small kindness to your future self)
  is specific, true and fresh — no journey/chapter/silver-lining cliche.
  Rhythmic and easy to repeat. Strongest of the four.

Candidate 3: "Make your bed tomorrow morning, then eat breakfast sitting
down — a new beginning starts with one ordinary thing done with care."
  Critique: warm and concrete, but over 120 characters, and "a new
  beginning" is a worn phrase. Rejected on length and freshness.

Candidate 4: "Write down the one thing you'll do before lunch, then do
it — a new beginning is a promise you keep to yourself today."
  Critique: actionable and has a nice idea, but borderline over 120
  characters and "a new beginning" is cliched. Weaker than candidate 2.

Revision of the winner (candidate 2): kept as drafted — the two actions
are small enough to do tonight, the em-dash turn lands the insight, and
"kindness to your future self" says something real about beginning again
without lecturing. One tightening was considered and rejected: dropping
"just" ("is one small kindness") would save 5 characters but lose the
soft, spoken warmth that carries criterion 2, so "just" stays.
Verified locally: 119 characters, one sentence, UTF-8, single line.
"""

import os

FINAL_LINE = (
    "Before bed tonight, tidy one drawer and text one friend \u2014 "
    "a fresh start is just one small kindness to your future self."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Atomic write: temp file in the same directory, then rename.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(FINAL_LINE)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
