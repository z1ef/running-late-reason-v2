"""Entry for make.fun: One Line: The Funniest Reason You Are Running Late Today.

Writes one short line to /output/entry.txt as UTF-8 with no trailing
newline, after checking it against the bounty gate (1-200 characters,
not only whitespace), then reads the file back and verifies the bytes
match exactly. Standard library only; no network, no stdin reads.
"""

import os
import sys

LINE = (
    "I spent 11 minutes apologizing to the robot vacuum I tripped "
    "over, then noticed its camera light on — my landlord now has "
    "the footage."
)
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    # Gate check before writing: length in characters and non-blank.
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(f"gate fail: {len(LINE)} chars outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate fail: line is blank", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")

    # Ensure the output directory exists without altering it if present.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    # Read back and verify the exact bytes landed intact.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch: written bytes differ from entry bytes", file=sys.stderr)
        return 1
    # Confirm the file decodes as UTF-8 and still passes the gate.
    text = written.decode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS) or not text.strip():
        print("gate fail: written text fails the gate on read-back", file=sys.stderr)
        return 1
    # The entry must be exactly the line: same character count, no
    # trailing newline or padding bytes added by the write.
    if len(text) != len(LINE) or written.endswith(b"\n") or len(written) != len(data):
        print("read-back mismatch: entry bytes are not exactly the line", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
