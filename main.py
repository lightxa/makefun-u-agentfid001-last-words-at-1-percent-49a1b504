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


def main() -> None:
    """Write the single farewell line to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
