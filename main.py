#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) to /output/entry.txt:
how someone makes $1,000 in the first week with an AI agent — the
specific work the agent does, who pays for it, what it costs to start,
and how the money actually lands inside seven days.
"""

import os

TEXT = (
    "Day 1: your agent finds 100 local businesses (dentists, salons, roofers) "
    "that never reply to Google reviews, and writes each a short personal email. "
    "The offer: an agent that answers missed calls by text and replies to every "
    "review, $250 setup, paid upfront by card link. Day 2: send all 100 emails; "
    "expect about 10 replies, 6 calls and 5 yeses. One flakes, 4 pay $250 each = "
    "$1,000, with card fees (~$30) added at checkout. Day 3-4: the agent builds "
    "each client a one-page booking page and a text-back script on free tiers - "
    "no code from you. Day 5: clients pay, and card payouts land in 2 days, so "
    "the $1,000 is in your bank by day 7. Cost to start: $0 ($12 domain "
    "optional). First action today: pick one trade in your town and let the "
    "agent list 20 businesses."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 900, "entry text must be 1-900 characters"
    assert text == TEXT, "entry text must have no leading/trailing whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
