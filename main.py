"""What the Elevator Would Say.

Writes one funny line (74 characters) to /output/entry.txt.

The line: the elevator speaks in its own voice -- it has lifted two
million people up and down, and not one of them has ever said thank
you. A grievance only a lift could hold.
"""

import os

ENTRY = "I've lifted two million people and not one of you has ever said thank you."

# The sealed gate accepts UTF-8 text of 1 to 120 characters, not only
# whitespace. Enforce the same bound here so a bad edit fails loudly
# instead of shipping an invalid entry.
assert ENTRY == ENTRY.strip() and 1 <= len(ENTRY) <= 120, "entry violates the gate"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read the file back and verify byte-exact output: a silent write
    # failure (disk full, wrong dir) must fail here, not at grading.
    with open(path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt differs from ENTRY"
    assert b"\n" not in written and b"\r" not in written, "entry must be one line"


if __name__ == "__main__":
    main()
