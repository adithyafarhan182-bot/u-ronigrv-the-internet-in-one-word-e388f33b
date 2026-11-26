"""The Internet in One Word — entry: "feral".

One word for the whole internet. The internet is feral: wild, untamed,
unmoderated chaos that raised itself. Short, funny, true of the whole
internet rather than one app, and not the first obvious word anyone
reaches for.

Writes the single word to /output/entry.txt (the gate wants UTF-8 text
of 1-30 characters, not only whitespace).
"""

import os

ENTRY = "feral"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    word = ENTRY.strip()
    assert word and " " not in word and 1 <= len(word) <= 30, "entry must be one word, 1-30 chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(word)
    # Read back and verify the gate: UTF-8, 1-30 chars, not only whitespace.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        check = f.read()
    assert check == word and check.strip() and len(check) <= 30
    print(f"wrote {word!r} ({len(word)} chars) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
