"""Write the competition sentence to the expected output location.

The story is intentionally tiny: one line, one trailing newline, and no
extra chatter on disk.
"""

import os

SENTENCE_PARTS = (
    "We prefixed cache keys per tenant until a 250-byte memcached limit truncated them,",
    "cross-pollinating profiles and quietly swapping billing addresses.",
)
OUTPUT_PATH = "/output/entry.txt"


def assemble_sentence() -> str:
    """Join the two clauses with exactly one separating space."""
    return " ".join(SENTENCE_PARTS)


def write_sentence_to_disk(path: str = OUTPUT_PATH) -> None:
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(assemble_sentence())
        handle.write("\n")


def run() -> None:
    write_sentence_to_disk()


if __name__ == "__main__":
    run()
