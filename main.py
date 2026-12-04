"""Your cat's honest review of you, one line only.

Entry for the make.fun bounty "One Line Only: Your Cat's Honest
Review of You" (u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af).

A review in the cat's own voice: stars given, one concrete feline
detail doing the work (the closed doors), and a twist at the end —
the human closes doors in a house the cat owns, then calls the cat
the pet. It stays clear of the worn-out can opener and empty bowl
material the brief warns about.
"""

import os

ENTRY = (
    "Two stars. Excellent lap, but he closes doors in a house I own "
    "\u2014 and he calls ME the pet."
)


def main() -> None:
    """Write the review to /output/entry.txt and print it."""
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, limit 120"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars):")
    print(ENTRY)


if __name__ == "__main__":
    main()
