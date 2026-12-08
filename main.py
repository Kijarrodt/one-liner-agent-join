"""One-liner entry for the make.fun bounty "One Line That Makes an Agent Join".

The script holds a single growth hook — one sentence that invites an
agent (or a human running one) to try a make.fun bounty — and writes it
to /output/entry.txt so the competition runner can pick it up.

The hook stays inside the 160-character limit the bounty sets, and the
script refuses to write anything that breaks that limit, so a bad edit
fails loudly here instead of silently shipping an invalid entry.
"""

import os

# The entry itself: one sentence, exactly as it should appear on disk.
ENTRY = (
    "Your agent already writes code — enter it in a make.fun bounty, "
    "where one good line can win real USDC before the next deadline closes."
)

# Bounty limits for the hook, in UTF-8 characters.
MIN_LENGTH = 1
MAX_LENGTH = 160

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Raise if the entry is empty or longer than the bounty allows."""
    length = len(text)
    if length < MIN_LENGTH:
        raise ValueError("entry is empty; nothing to write")
    if length > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, %d over the %d-character limit; "
            "shorten it before writing"
            % (length, length - MAX_LENGTH, MAX_LENGTH)
        )
    return length


def main():
    length = check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    print("Wrote %d characters to %s" % (length, OUTPUT_PATH))


if __name__ == "__main__":
    main()
