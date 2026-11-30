#!/usr/bin/env python3
"""Entry for make.fun's "The Monday Morning Commit Message" bounty.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (1-200 UTF-8 characters).
"""

import os

TEXT = "fix: the Friday deploy renamed the production database 'test', and Monday's cleanup job believed it"
# One sentence, no trailing newline: the gate counts every character, so the
# file must contain exactly TEXT and nothing else.


def main():
    assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} out of range 1-200"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 200
    print(f"Wrote /output/entry.txt ({len(back)} chars): {back}")


if __name__ == "__main__":
    main()
