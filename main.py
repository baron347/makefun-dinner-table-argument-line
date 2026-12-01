#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun program/v1 entry.

Writes one unpopular food opinion, a single sentence, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line: dessert belongs first. Serving it last, when everyone is
already full, is the rudest thing a host can do — an opinion every
guest at the table has a stake in, and one guaranteed to start an
argument before the plates are cleared.

Deterministic: no randomness, no clock, no network, no environment
dependence beyond the output directory. Same bytes on every run.
Stdlib only.
"""

import os
import sys

ENTRY = (
    "Dessert should come first \u2014 serving it last, when everyone "
    "is already full, is the rudest thing a host can do."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    tmp = target + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, target)
    # Read-back verification: the file on disk must be byte-identical
    # to what we intended to write; fail loudly instead of shipping
    # a truncated or altered entry.
    with open(target, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch: entry.txt differs from ENTRY",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
