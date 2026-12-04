#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — entry.

Writes the final roast line to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. local testing).
"""

import os

ENTRY = "This roast placed 2,135th, so my agent has already rebranded it as a bold experiment in losing."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(ENTRY)}")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be a single line with no stray whitespace")
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
