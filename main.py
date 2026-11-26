#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes a single hand-written line to /output/entry.txt: the one
sentence this older self would send back to their younger self.

The line: a warning about a shortcut through the neighbour's
garden. One small decision — a knee, a best friend, twenty summers
of limping past the same fence — and the older self is the only one
who knows what it really cost. Concrete, a little stinging, warm
rather than sentimental, and it lands in one breath.

The program is deterministic, uses only the standard library, and
produces the exact same output on every run. No network, no
randomness, no dependencies.
"""

import os

# The entry: one line, well under the 200-character gate
# (checked again at write time).
LINE = (
    "Skip the shortcut through the neighbour's garden, kid — "
    "it costs you a knee, a best friend, and twenty summers "
    "limping past her fence."
)

MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    # One sentence only: the brief allows no second sentence, so a
    # second sentence-ender anywhere but the very end is a failure.
    body = line.rstrip(".!?")
    if any(mark in body for mark in (".", "!", "?")):
        raise SystemExit("line must be a single sentence")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and confirm the file holds exactly the line.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: file does not match the line")
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
