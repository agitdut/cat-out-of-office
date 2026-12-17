"""Cat's Out-of-Office: one deterministic line, written to /output/entry.txt."""

import os
import sys

# The auto-reply the cat sets up while its human is away on vacation.
# It has to read as an out-of-office reply first, then as a cat: the
# promotion to acting manager, the review process (sit, stare, knock
# off the counter), and a reply time set by nap schedule, not office
# hours. One line, well under the 200-character gate.
LINE = (
    "Auto-reply from the cat: my human's on vacation, so I'm in charge. "
    "Your email was sat on for warmth, stared at for authority, and "
    "knocked off the counter. Reply after my nap."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Fail hard rather than ship a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    return line


def output_path() -> str:
    """Prefer /output (the grader), fall back to ./output locally."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
