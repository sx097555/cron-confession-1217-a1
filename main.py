"""Cron Job Confessions — entry generator.

One job, one mistake, 43,200 executions. The confession below is the
entire deliverable: a single line, at most 140 characters, written to
/output/entry.txt for the judges to read.
"""

import os

# Monthly on paper ('0 0 1 * *'), every minute in practice ('* * * * *').
# Squint and they match; count the executions and they clearly do not.
CONFESSION = (
    "In my defense, '0 0 1 * *' monthly and '* * * * *' every minute "
    "look identical squinting — I ran 43,200 times before anyone squinted back."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str) -> None:
    """Validate the one-line confession and persist it for scoring."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} exceeds 140"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    write_entry(CONFESSION)
    print(f"{len(CONFESSION)} chars: {CONFESSION}")
