#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery.
"""

import os

LINE = "One percent left, so this is my will: my 47 tabs go to the toaster, which browns bread in two minutes while I've been 'almost done' since Tuesday."


def main() -> None:
    # One fixed, deterministic line: no randomness, no input, no clock.
    text = LINE.strip()
    # Mirror the sealed gate: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space.
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
