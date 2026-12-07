#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to /output/entry.txt.
Deterministic: no input, no network, no randomness — the same joke
every run, so the two grader runs produce identical output.
"""

import os

JOKE = (
    "I asked AI to write my dating profile and it described me as "
    "'a limited-edition human \u2014 fully functional, no longer supported.'"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    joke = JOKE.strip()
    assert joke, "joke must not be empty"
    assert "\n" not in joke, "joke must be a single line"
    assert len(joke) <= 280, f"joke is {len(joke)} characters, over the 280 limit"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly one line of text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(joke)


if __name__ == "__main__":
    main()
