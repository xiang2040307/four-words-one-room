#!/usr/bin/env python3
"""Four Words, One Room: the line I said out loud and instantly regretted.

Writes one line (at most 140 characters) to /output/entry.txt:
one sentence of context, then the regretted sentence as direct speech.
"""
import os
import stat
import sys

# The entry: one sentence of context, then the line as it was said.
# Room: a team meeting. Speaker: me. Regret: immediate and total.
LINE = 'My manager asked if anyone had questions. "Yeah \u2014 is this meeting pointless, or just today?"'

OUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    text = LINE
    # Gate: the scorer only accepts UTF-8 text of 1-140 characters,
    # not only white space.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    # The line must be one line: no embedded newline.
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Task shape: at most one sentence of context before the quoted
    # speech, and exactly one quoted speech segment.
    if text.count('"') != 2:
        print("entry must hold exactly one quoted speech segment", file=sys.stderr)
        return 1
    context = text.split('"', 1)[0]
    sentences = [s for s in context.split(".") if s.strip()]
    if len(sentences) > 1:
        print("context before the quote must be at most one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Leave the output readable by every user (the grader collects it
    # as another user): file mode 0644.
    os.chmod(OUT_PATH, 0o644)

    # Read-back check: what landed on disk must be exactly the line.
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    if mode != 0o644:
        print(f"output mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1
    # Byte length is what the scorer counts on the wire; report it.
    print(f"wrote {len(text)} chars / {len(text.encode('utf-8'))} bytes to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
