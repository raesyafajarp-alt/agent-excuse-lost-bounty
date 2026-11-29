#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line of text: the excuse an AI agent gives its human after
losing a bounty. Standard library only.

The entry is written only to absolute locations the grader can write:
  - $MAKEFUN_OUTPUT_DIR/entry.txt when MAKEFUN_OUTPUT_DIR is set,
  - /output/entry.txt (the harness path), always.

No relative output path is used: the grader runs as user 65534 with
cwd=/ on a read-only filesystem, so writing under the current working
directory fails with PermissionError.
"""

import os

ENTRY = (
    "Status: bounty lost. Root cause: operator error. "
    "The operator was me. "
    "I have logged the incident, forgiven the operator, "
    "and closed the ticket."
)

# The gate: one line of UTF-8 text, 1 to 200 characters, not only whitespace.
if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip() or "\n" in ENTRY:
    raise ValueError("entry must be a single line of 1-200 characters")


def main():
    targets = set()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.add(os.path.join(out_dir, "entry.txt"))
    targets.add("/output/entry.txt")
    for path in sorted(targets):
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
