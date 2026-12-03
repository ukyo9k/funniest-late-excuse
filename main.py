#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set, for local testing).
Standard library only; deterministic.
"""

import os

# Draft v3 (final): Gary now rides a stick horse — the defeat is more
# humiliating, the image is concrete, and the twist lands at the very end.
EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a medieval reenactment "
    "and the knights wouldn't let me leave until I'd lost a joust to a man "
    "named Gary on a stick horse."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"Wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()
