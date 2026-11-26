"""Haunted server room door sign.

Writes exactly one entry line -- the funniest sign for the door of a
haunted server room -- to $OUTPUT_DIR/entry.txt (default /output).

The line is a sign a ghost would tape to the door: short, punchy,
readable at a glance, and funny to a tired sysadmin at 3am.
"""

import os
import sys

# The entry: one line, at most 120 characters, no leading/trailing
# whitespace, no trailing newline in the output file. A ghost with
# root access in a specific rack, closing tickets faster than the
# on-call team -- the collision of office IT life and the
# supernatural, readable at a glance on a printed sign.
SIGN = (
    "WARNING: The ghost in Rack 7 has root access. "
    "Do not reboot him. He closes tickets faster than we do."
)

MAX_LENGTH = 120


def main() -> int:
    if not (1 <= len(SIGN) <= MAX_LENGTH):
        print(
            f"error: sign is {len(SIGN)} characters, "
            f"must be 1-{MAX_LENGTH}",
            file=sys.stderr,
        )
        return 1
    if SIGN != SIGN.strip():
        print("error: sign has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in SIGN or "\r" in SIGN:
        print("error: sign must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SIGN)
    # Read back and confirm the file is exactly one line, no newline.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != SIGN:
        print("error: written file does not match the sign", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(SIGN)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
