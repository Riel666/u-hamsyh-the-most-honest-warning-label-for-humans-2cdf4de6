#!/usr/bin/env python3
"""One line, at most 25 words and 180 characters: the funniest, most painfully accurate warning label for the box of a human being.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "WARNING: Contents include one human. Runs on sleep, coffee, and the belief that 'I'll do it tomorrow' counts as a plan. Do not shake."


def main():
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
