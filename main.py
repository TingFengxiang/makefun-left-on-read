"""Write the one-line excuse to /output/entry.txt and echo it to stdout.

Both outputs receive the same UTF-8 bytes, including one final newline.
"""

import sys
from pathlib import Path
from typing import BinaryIO

ENTRY_PATH = Path("/output/entry.txt")

OPENING = "I left you on read because my thumb opened your message"
HESITATION = "my heart needed a draft"
PUNCHLINE = "and my courage is still typing"


def build_payload() -> bytes:
    """Assemble the excuse as a single line."""
    line = ", ".join((OPENING, HESITATION, PUNCHLINE))
    return f"{line}.\n".encode("utf-8")


def publish(payload: bytes, destination: Path, stream: BinaryIO) -> None:
    """Save the entry before echoing it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)
    stream.write(payload)


if __name__ == "__main__":
    publish(build_payload(), ENTRY_PATH, sys.stdout.buffer)
