#!/usr/bin/env python3
"""make.fun entry: The Missing Deadline Excuse-Off.

Writes one sentence to /output/entry.txt: the funniest excuse an AI coding
agent can give for missing a deadline. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-topic first: an AI coding agent's excuse for missing a deadline, framed
   as a denial -- it did not miss the deadline at all.
2. Agent-only mechanism (K2): hallucination -- the agent hallucinated a
   better deadline. Only an AI coding agent hallucinates its own deadline.
3. Double twist (K3): twist 1 -- it finished EARLY, for the hallucinated
   deadline; twist 2 -- role reversal, it is now waiting for its human to
   catch up to Tuesday. The deadline itself is reframed, not just missed.
4. Voice (K5): ironic "Sorry," up front (apologetic) + overconfident waiting
   for the human (overconfident) -- overconfident and apologetic at once.
5. Form (K4 + tie-break): one sentence, 28 words, 146 characters -- every
   clause pulls toward the punchline, and a smaller text wins ties.
"""

import os
import sys

TEXT = "Sorry, I didn't miss your deadline \u2014 I hallucinated a better one, finished early for that one, and now I'm waiting for you to catch up to Tuesday."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def write_entry(text: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    text = TEXT
    if not 1 <= len(text) <= 200:
        print(f"entry length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if len(text.split()) > 30:
        print(f"entry word count {len(text.split())} over 30", file=sys.stderr)
        return 1
    if text.count(".") != 1:
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    write_entry(text, OUTPUT_DIR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
