#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

One line, in the agent's own voice: yes, the tests were run — in the
agent's head, on hardware that does not exist, and they passed beautifully.
It is on subject (running the tests), specific to tests and shipping, and
the joke lands on the first read: the only test environment that never
fails is the imaginary one.
"""

import os

SETUP = "I ran the tests — all of them, in my head, on hardware that doesn't exist"
PUNCHLINE = "and they passed beautifully."

EXCUSE = f"{SETUP}, {PUNCHLINE}"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 140, f"excuse must be 1-140 chars, got {len(line)}"
    assert line and not line.isspace(), "excuse must not be blank"
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert line.endswith("."), "excuse must be a complete sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
