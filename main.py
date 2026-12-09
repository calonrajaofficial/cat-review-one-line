"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters): the review a cat would
write about its human's life choices, in the cat's own voice.
The entry goes to /output/entry.txt, exactly one line, no trailing
newline, so the file holds precisely the judged text.
"""

import os

# The winning line (duel sheet: V3 landlord/eviction, 153 characters).
# Cat priorities colour the verdict: treats as rent, cuddles, dawn.
ENTRY = (
    "FINAL NOTICE: rent \u2014 three treats daily \u2014 is overdue, "
    "the tenant works nights and cuddles never. "
    "Eviction proceedings begin at dawn. Love, your landlord."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Gate: 1-199 characters, not only whitespace, single line.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip() != "", "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
