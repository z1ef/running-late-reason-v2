"""make.fun entry: "One Line: The Funniest Reason You Are Running Late Today".

The program emits a single humorous sentence to /output/entry.txt.
The bytes written are UTF-8 with no trailing newline. Before writing,
the sentence is validated against the bounty gate: between 1 and 200
characters long and not composed solely of whitespace. After writing,
the file is read back and compared byte for byte so a corrupt or
partial write is reported as a failure instead of passing silently.

Only the Python standard library is used. The program reads nothing
from stdin and performs no network access.
"""

import os
import sys

# The entry text. This is the complete submission content; the file
# written to disk must contain exactly these characters and nothing
# else (no trailing newline, no padding).
LINE = (
    "I spent 11 minutes apologizing to the robot vacuum I tripped "
    "over, then noticed its camera light on — my landlord now has "
    "the footage."
)

# Destination path. The ENTRY_OUTPUT environment variable lets local
# tests redirect the output to a temporary location; in the grading
# environment the default /output/entry.txt is used.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

# Gate bounds from the bounty requirements, counted in characters
# (not bytes): the entry must be at least 1 and at most 200 long.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> bool:
    """Return True when text satisfies the bounty gate."""
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return False
    if text.strip() == "":
        return False
    return True


def main() -> int:
    # Reject the entry up front if it would not pass the gate.
    if not validate(LINE):
        print(
            f"gate fail: entry has {len(LINE)} chars, "
            f"allowed range is {MIN_CHARS}-{MAX_CHARS} and text must be non-blank",
            file=sys.stderr,
        )
        return 1

    payload = LINE.encode("utf-8")

    # Create the parent directory when it is missing. An existing
    # directory is left completely untouched: this program never
    # chmods, removes, or renames the output directory itself.
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    # Read-back verification: the bytes on disk must equal the bytes
    # we intended to write, decode cleanly as UTF-8, and still pass
    # the gate. A trailing newline would make the file differ from
    # the entry, so it is treated as a mismatch.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()

    if written != payload:
        print("read-back mismatch: file bytes differ from entry bytes", file=sys.stderr)
        return 1

    decoded = written.decode("utf-8")
    if not validate(decoded):
        print("gate fail: written text fails the gate on read-back", file=sys.stderr)
        return 1
    if len(decoded) != len(LINE) or written.endswith(b"\n"):
        print("read-back mismatch: entry bytes are not exactly the line", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
