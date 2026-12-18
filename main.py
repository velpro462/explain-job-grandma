"""Explain Your Job to Grandma in One Line — make.fun Mini entry.

Writes one sentence (at most 25 words, 1-200 characters) explaining a
modern job so a grandma both understands it and laughs.
"""

import os

# The job: a paid online influencer / sponsored food reviewer.
# 95 characters, 17 words — inside the 200-char gate and 25-word limit.
ENTRY = (
    "Companies pay me to taste their soup online and act amazed, "
    "like I've never had yours, Grandma."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    # Task: one sentence of at most 25 words.
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words, limit is 25"
    assert ENTRY.endswith("."), "entry must be a single sentence ending in a period"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
