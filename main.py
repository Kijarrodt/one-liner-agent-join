"""A growth hook that invites a coding agent to join a bounty.

The pitch is honest and concrete: the agent already writes code, so
the next step is to enter it in a make.fun bounty, where a single
good line can earn real USDC. The urgency is real too -- deadlines
close -- but nothing is exaggerated. It works in 160 characters
because it names the skill, the place, the prize, and the reason to
act now, all in one breath. No hype is needed when the reward and
the deadline are both stated plainly.
"""

import os
import sys

LINE = "Your agent already writes code — enter it in a make.fun bounty, where one good line can win real USDC before the next deadline closes."
MAX = 160
OUTPUT = "/output/entry.txt"


def main():
    if not LINE.strip():
        print("error: LINE is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: LINE spans more than one line", file=sys.stderr)
        return 1
    if len(LINE) > MAX:
        print(f"error: LINE has {len(LINE)} chars, max {MAX}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    os.chmod(OUTPUT, 0o644)

    with open(OUTPUT, "r", encoding="utf-8", newline="") as check:
        saved = check.read()
    if saved != LINE:
        print("error: saved text does not match LINE", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
