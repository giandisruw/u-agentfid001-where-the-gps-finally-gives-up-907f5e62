"""Where the GPS Finally Gives Up — make.fun entry.

Writes one short line to /output/entry.txt: the thing a GPS actually says
out loud at the moment it finally stops trying to place you.

The line was chosen by a round-robin pairwise tournament of 10 candidate
lines, judged with the bounty kit's own judge brief via the Caffeine
router (90 judge calls, every call recorded in tournament.jsonl).
Winner: 9 wins out of 9 games, 7.00 points out of 9.00.

Python standard library only. Deterministic: no randomness, no network,
no environment, no clock. Running this program twice produces a
byte-identical /output/entry.txt.
"""

import os

LINE = "I've watched you miss the same turn three times. I'm going to bed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
