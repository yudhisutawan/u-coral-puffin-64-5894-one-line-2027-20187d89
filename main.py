#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold sentence (137 characters) predicting AI and
Bitcoin in 2027 to /output/entry.txt. Stdlib only, deterministic.
"""

import os

ENTRY = (
    # Tournament winner: 18 candidates (10 local + 8 Hermes), judged
    # pairwise on the house brief — boldness first, then wit,
    # punchiness, memorability. This line beat Hermes H7 in the final:
    # a concrete wealth-transfer claim across two subjects (AI + BTC)
    # with an aphoristic kicker ("don't value paper... don't trust
    # kings") that rewards a second read. Tightened from Hermes H5
    # ("bottom fifty percent of humans" -> "bottom half of humanity").
    "In 2027, AI agents will own more Bitcoin than the bottom half "
    "of humanity, because machines don't value paper and they don't "
    "trust kings."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
