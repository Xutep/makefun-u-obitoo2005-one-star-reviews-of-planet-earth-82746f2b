#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth.

Writes a single plain-text line - the funniest one-star review of
Planet Earth we could fit under 160 characters - to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network,
stdlib only.
"""

import os

REVIEW = (
    "One star. Brochure promised paradise; got Mondays, mosquitoes, "
    "and a landlord who has ignored my climate complaints for "
    "4.5 billion years."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
