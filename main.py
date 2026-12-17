"""Cautionary Tale: one line, the funniest excuse for being late to work.

The program writes a single line to entry.txt in the output directory.
The line is built around the most universal morning trap there is:
being ready on time, sitting down "for one minute" fully dressed,
and waking up as the warning story everyone else learns from.
It is short enough to say out loud to a manager, harmless, and the
punchline arrives on the closing three words.
"""

import os

# The excuse itself: setup, trap, and punchline in one breath.
EXCUSE = (
    "Sorry I'm late: I was ready on time, sat down 'for one minute' "
    "fully dressed, and woke up a cautionary tale."
)


def main() -> None:
    """Write the one-line excuse to entry.txt in the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # The gate accepts UTF-8 text of 1 to 140 characters on one line.
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
