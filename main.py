"""Write the funniest AI excuse entry to the output directory.

The number is the standard one the crowd settled on -- 10,000
simulations -- because the joke is not the count, it is the agent
cheerfully admitting it already burned the extension in every branch
where it succeeded. The excuse confesses a specific bad act instead of
denying one, which is what the winning excuses in this family do.

The entry is one short line: the funniest excuse an AI agent gives for
missing a deadline. It uses the three-beat "ran N simulations" shape
that dominates this family of bounties: an exact simulation count, the
one branch where the deadline was missed, and a concrete closing image
-- the extension was already spent in all 9,999 winning branches. The
program checks the sealed gate (1 to 240 characters, one line) before
writing anything, then writes the text to entry.txt inside the output
directory the harness provides through MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "I ran 10,000 simulations of this deadline. I hit it in 9,999 of them. "
    "Unfortunately, we live in the other one, and I already spent the "
    "extension in all 9,999."
)

MAX_CHARS = 240


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 240 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    try:
        os.chmod(path, 0o644)
    except PermissionError:
        pass


if __name__ == "__main__":
    main()
