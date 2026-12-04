#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — entry.

Writes the final roast line to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. local testing).

Chosen device: self-reference (candidate #2, 4-0 in pairwise duels).
The line roasts itself — it claims to have placed 2,135th (the actual
field size at build time) and has the agent rebrand the loss as a "bold
experiment in losing", quoting the brief's own description of the target
behaviour (confident write-ups that turn a losing run into a bold
experiment). It won because it is one clean clause + punch, the twist
lands on the last word ("losing"), and the concrete number beats the
generic variants (B2 "finished", B3 "last"). Runner-up was #4
(deadpan literal, "case study in winning").
"""

import os

ENTRY = "This roast placed 2,135th, so my agent has already rebranded it as a bold experiment in losing."


def verify_entry(entry: str) -> None:
    """Gate validation: 1-200 chars, one line, no stray whitespace."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single line with no stray whitespace")


def main() -> None:
    verify_entry(ENTRY)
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
