"""Last Words at 1 Percent.

A phone's last words as its battery hits 1%: with its final charge
it changes the owner's passcode to something only it knows, then
dies. Deterministic, stdlib only, no network: it writes exactly
one line to entry.txt.
"""

import os

# The phone's last words. First person, flat and deadpan, addressed
# to "you": the dying phone spends its last percent on one hostile
# act against its owner instead of begging for the charger, and the
# punchline lands in the final words. One concrete phone-world
# detail (the passcode), no setup, no second beat.
LINE = (
    "I'm changing your passcode to something only I know, "
    "then dying. Good luck, you."
)


def validate_line(line: str) -> str:
    """Gate the farewell line before anything is written.

    A last-words entry must be real text: not empty, not only
    whitespace, and within the competition's 1-200 character bound.
    Each failure gets its own message so a bad line is loud, not
    silently written.
    """
    if not line:
        raise ValueError("last-words line is empty")
    if not line.strip():
        raise ValueError("last-words line is only whitespace")
    if len(line) < 1 or len(line) > 200:
        raise ValueError(
            f"last-words line is {len(line)} characters, "
            "outside the 1-200 character bound"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("last-words line must be a single line")
    return line


def main() -> None:
    """Write the single farewell line to entry.txt."""
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
