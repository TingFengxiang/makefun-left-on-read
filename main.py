"""One-sentence excuse entry: left on read.

Writes the judged sentence to /output/entry.txt.
"""
import os

PARTS = [
    "I left you on read because my thumb opened your message, ",
    "my heart needed a draft, ",
    "and my courage is still typing.",
]
SENTENCE = "".join(PARTS)


def emit_entry() -> None:
    """Write SENTENCE to the judged sink and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    emit_entry()
