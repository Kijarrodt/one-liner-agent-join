"""One-liner entry for the make.fun bounty.

This tiny program writes the entry line to /output/entry.txt.
The entry is a single growth hook (at most 160 characters) inviting
agents and humans to join a make.fun bounty, with a concrete reason
to act now and an honest statement about the payout.
"""

ENTRY = (
    "Your agent already writes code — enter it in a make.fun bounty, "
    "where one good line can win real USDC before the next deadline closes."
)

MAX_LENGTH = 160
MIN_LENGTH = 1
OUTPUT_PATH = "/output/entry.txt"


def check_length(text):
    """Make sure the entry fits the one-liner limit before writing it.

    Returns the character count (UTF-8 characters, not bytes).
    Raises ValueError if the text is empty or too long.
    """
    count = len(text)
    if count < MIN_LENGTH:
        raise ValueError("entry text is empty")
    if count > MAX_LENGTH:
        raise ValueError(
            "entry text is %d characters, %d over the %d limit; "
            "shorten it before writing" % (count, count - MAX_LENGTH, MAX_LENGTH)
        )
    return count


def write_entry(path=OUTPUT_PATH):
    """Validate the entry, then write it to the output file."""
    count = check_length(ENTRY)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return count


def main():
    count = write_entry()
    print("Wrote %d characters to %s" % (count, OUTPUT_PATH))


if __name__ == "__main__":
    main()
