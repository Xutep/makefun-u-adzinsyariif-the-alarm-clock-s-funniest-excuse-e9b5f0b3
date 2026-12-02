"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line, the excuse an alarm clock gives its owner for
failing to wake them up, to /output/entry.txt.

Deterministic, standard library only, no network, no randomness.
"""

import os

# The excuse itself, spoken by the clock. One line, 78 characters.
EXCUSE = "My snooze button filed a restraining order against you, so I let you sleep in."

MAX_CHARS = 100


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("excuse is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(line)} chars, over the {MAX_CHARS} cap")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back and verify the exact bytes we meant to write.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        raise SystemExit("round-trip check failed: entry.txt differs")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
