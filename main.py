"""The Houseplant's Long Memory — make.fun entry.

Writes one line: the note a neglected houseplant leaves for the person who
forgot to water it. The line stays polite on the surface and cutting
underneath, uses one concrete detail of plant life (the crispy edges of its
leaves), and never explains itself.

Design (from the published judge brief, most important first):
  1. One line spoken by the houseplant about being neglected, passive-aggressive.
  2. Courtesy, not complaint: it opens "Don't worry about me" and the sting
     arrives as backhanded praise — applauding the owner's consistency, the
     one thing the owner has been consistent about being the neglect.
  3. One concrete detail: crispy leaf edges.
  4. A single line, no setup, no explanation of the joke.
  5. The plant's own weary, pointed voice.

Deterministic and offline: Python 3 standard library only, no input, no
network. Writes the fixed line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), exactly as the gate expects: UTF-8 text of
1-200 characters, not only whitespace, one line, no trailing newline.
"""

import os

NOTE = (
    "Don't worry about me \u2014 the crispy edges on my leaves are just "
    "my way of applauding your consistency."
)


def main() -> None:
    # Self-check the gate before writing: UTF-8 text of 1-200 characters,
    # not only whitespace, a single line. Fail loudly rather than submit
    # an entry the sealed scorer would refuse.
    if not 1 <= len(NOTE) <= 200:
        raise ValueError("note must be 1-200 characters, got %d" % len(NOTE))
    if not NOTE.strip():
        raise ValueError("note must not be only whitespace")
    if "\n" in NOTE or "\r" in NOTE:
        raise ValueError("note must be a single line")
    NOTE.encode("utf-8")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
