"""Pitch a Game in One Line — entry program.

Writes the one-line pitch for the original game ECHO HARVEST to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
"""

import os

PITCH = (
    "ECHO HARVEST: plant sounds in a silent valley - a shout grows a bridge, "
    "a whisper opens a door - then walk the world your own voice built."
)


MAX_CHARS = 140  # the competition gate: 1..140 characters, one line


def check_pitch(text: str) -> str:
    """Return the pitch unchanged, or raise if it would fail the gate."""
    if not text.strip():
        raise ValueError("pitch must not be blank")
    if "\n" in text:
        raise ValueError("pitch must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main() -> None:
    pitch = check_pitch(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(pitch + "\n")
    print(f"wrote {path} ({len(pitch)} chars)")


if __name__ == "__main__":
    main()
