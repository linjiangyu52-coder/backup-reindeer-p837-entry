#!/usr/bin/env python3
"""Write the one-line entry naming Santa's backup reindeer.

The contest gate reads /output/entry.txt and requires UTF-8 text of
1 to 160 characters, so this program writes exactly one line there.
OUTPUT_DIR can override the directory for a local test run.
"""

import os

# The joke: the fog is both the reason he is called in for Rudolph
# and the reason he is late, so he gets blamed either way.
LINE = (
    "Meet Weather Delay, Santa's backup reindeer: called in for "
    "the fog, then blamed for being late in it."
)


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line is {len(LINE)} characters, cap is 160")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}: {LINE}")


if __name__ == "__main__":
    main()
