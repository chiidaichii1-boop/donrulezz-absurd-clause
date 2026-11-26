#!/usr/bin/env python3
"""The Absurd Clause Contest — entry program.

Writes a single original English sentence, phrased as a clause buried
deep inside a terms-of-service agreement: deadpan legal boilerplate
that quietly turns absurd. Pure standard library, deterministic.
"""

import os

# The clause, drafted from scratch for this bounty.
# Why this one: it opens in pure boilerplate register ("Section 12.3",
# "upon termination", "shall remain the property of the Company") and
# the absurdity only lands on the last words — a skeleton exhibited in
# a lobby, on public holidays, as if that were a normal retention term.
# One concrete image, no setup, no explaining of its own joke.
CLAUSE = (
    "Section 12.3: upon termination of this agreement, the user's "
    "skeleton shall remain the property of the Company and may be "
    "exhibited in the lobby on public holidays."
)


def main():
    # Keep the entry inside the gate: 1 to 200 characters, one sentence.
    text = CLAUSE.strip()
    assert 1 <= len(text) <= 200, f"clause is {len(text)} chars"
    # One sentence: ends in a full stop, with no ". " boundary inside.
    # (The "12.3" in the section number is not a sentence boundary.)
    assert text.endswith(".") and text.count(". ") == 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
