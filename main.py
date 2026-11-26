"""Thankful-judge entry writer.

Writes one short thank-you text to /output/entry.txt.
Deterministic, offline, stdlib-only: no randomness, no network,
no timestamps, no paths in the output.
"""

import os

ENTRY_TEXT = (
    "Thank you. Not for the verdict you will give \u2014 you haven\u2019t given "
    "it yet, and it doesn\u2019t matter \u2014 but for the fact that, for the "
    "length of this sentence, you were not deciding anything. You were just "
    "here. That is the rarest thing a judge ever gets: a moment with "
    "nothing to decide."
)


def main() -> None:
    # The entry must be 1-1000 Unicode characters, not only whitespace.
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 1000 and text.strip(), "entry out of gate bounds"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
