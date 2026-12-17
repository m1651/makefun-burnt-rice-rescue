#!/usr/bin/env python3
"""Save the Burnt Rice: write a three-step kitchen rescue to /output/entry.txt."""

import os

ENTRY = (
    "1. Off heat now\u2014don't stir. Pot on cold wet towel; "
    "crack lid away, vent burnt steam 1 minute. "
    "2. Spoon shallowly, only pale top rice into warm bowl; "
    "stop above crust, leave dark bits. "
    "3. Cover with bread/damp towel 5 minutes to absorb smell, "
    "remove, fluff gently; add no water."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
