#!/usr/bin/env python3
"""One funny, believable prediction about ordinary life in 2030.

The entry is a single wholesome line (well under the 160-character cap)
written to /output/entry.txt when that directory exists, otherwise to
./output/entry.txt, so it reproduces identically anywhere.
"""

import os

# A small domestic scene a decade out: helpful appliances, gentle
# judgement, and a human who is still very much in charge of cake.
PREDICTION = (
    "By 2030, my fridge will order a salad after my 2 a.m. cake, and "
    "the vacuum robot will clean the crumbs while pretending not to judge."
)


def output_path():
    """Return where the judge reads the entry, with a local fallback."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 160, "prediction must be 1-160 characters"
    assert "\n" not in line, "prediction must stay on one line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
