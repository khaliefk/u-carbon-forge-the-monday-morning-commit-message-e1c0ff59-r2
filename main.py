#!/usr/bin/env python3
"""Write the Monday-morning commit message to /output/entry.txt.

One sentence, in the voice of a git commit message, explaining why
production broke on Monday morning. The line is chosen in code so the
program is deterministic: every run writes exactly the same entry.
"""

import os

MESSAGE = "fix: Friday's deploy survived the weekend because nobody used it, then Monday logged in"


def main() -> None:
    text = MESSAGE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count(".") <= 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
