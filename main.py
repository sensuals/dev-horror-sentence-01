"""Write one one-sentence developer horror story to /output/entry.txt.

The story is fixed at build time so every run writes identical bytes:
no network, no clock, no randomness, standard library only.
"""

import os

STORY = (
    "The CDN cached the first logged-in homepage it saw, so 12,000 "
    "customers spent the morning reading one stranger's invoices."
)

# The competition gate accepts 1 to 200 UTF-8 characters in exactly one
# sentence; keep the fixed story inside it so a careless edit fails here.
assert 1 <= len(STORY) <= 200
assert STORY.endswith(".") and STORY.count(".") == 1


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
