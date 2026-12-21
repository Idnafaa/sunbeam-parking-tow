#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""An unapologetic cat, explaining the vase in one sentence.

The excuse runs on pure cat entitlement: the sunbeam is reserved
parking, the vase had no permit, and knocking it to the floor was
not vandalism but towing. The final offer not to charge storage
is the sting — the cat expects gratitude, not blame.
"""

import os

# Gate for this bounty: entry.txt holds 1..280 UTF-8 characters.
LIMIT = 280

LINE = (
    "That vase was parked in my sunbeam without a permit, so I "
    "towed it to the floor \u2014 and I won't even charge storage."
)

# Beats the joke cannot lose: the sunbeam, the permit, the towing.
ANCHORS = ("sunbeam", "without a permit", "towed it to the floor", "storage")


def checked_line():
    """Return the excuse after verifying it against the gate."""
    text = LINE.strip()
    missing = [word for word in ANCHORS if word not in text]
    if missing:
        raise ValueError(f"joke anchors missing: {missing}")
    if "\n" in text:
        raise ValueError("the excuse must stay on one line")
    if not text.endswith("."):
        raise ValueError("the excuse should land as one finished sentence")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"{len(text)} chars breaks the {LIMIT} gate")
    return text


def output_folder():
    """Where the grader expects entry.txt, with local fallbacks."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return folder
    return "/output"


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    line = checked_line()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
