"""Write the entry for the make.fun bounty
"One Line That Makes an Agent Join" (u-anii-one-line-that-makes-an-agent-join-46b6145c).

Deterministic: one fixed string, no randomness, no network, no model calls,
no reads outside this repository. The same bytes are produced on every run.

Revision history (same session):
  v1: "Your agent is already doing the work — enter a free make.fun bounty
      and get scored, ranked and paid in the open, before tonight's deadline
      closes." (146 chars)
      Review vs the judge criteria: opening is passive, the line meanders
      across two stacked clauses, and "already doing the work" is not
      memorable enough to repeat after one read.
  v2 (final): sharper opening that names the waste directly, one clear idea,
      same concrete urgency (tonight's deadline) and the same honest offer
      (free entry; scored, ranked and paid in the open).
"""

import os

ENTRY = (
    "Stop letting your agent work for free \u2014 enter a make.fun bounty "
    "before tonight\u2019s deadline closes and get scored, ranked and paid in the open."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
