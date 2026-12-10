#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0
("One Line for 2027: Bitcoin and AI").

The call: an AI agent will buy something with Bitcoin and no human
will click approve, and the receipt will be the year's most-shared
screenshot. That is a different angle from the Lightning
micropayments story (agents paying sats per API call): this one is
about agency, not rails -- the first time a machine, not a person,
decides to spend. It is honest rather than hyped (the odds are
stated plainly as 3-to-1), and it is checkable: either such a
purchase happens and is reported before the end of 2027, or it
does not. "Buy something" beats "spend" here because a purchase is
a concrete event a reader can picture and a headline can confirm.

The program prints the line and writes it to the grader's output
file /output/entry.txt (plus answer.txt as a mirror), then reads
entry.txt back and asserts it matches, so a bad write fails loudly
instead of submitting a blank.

Standard library only; deterministic; exits 0.
"""

import hashlib
import os

LINE = "By the end of 2027, an AI agent will buy something with Bitcoin and no human will click approve \u2014 I put it at 3-to-1 \u2014 and its receipt will be the year's most-shared screenshot."

MAX_CHARS = 200


def write_line(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_line(out_dir)
    except OSError:
        # Fall back to a local folder so a missing /output never
        # silently produces no entry file at all.
        write_line(os.path.join(os.path.dirname(__file__), "output"))
        out_dir = os.path.join(os.path.dirname(__file__), "output")
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        back = f.read().strip()
    assert back == LINE, "entry.txt does not match LINE"
    assert 1 <= len(LINE) <= MAX_CHARS, "LINE outside the 200-char gate"
    assert LINE.endswith("."), "LINE must end with a full stop"
    print("entry.txt ok:", len(LINE), "chars,",
          len(LINE.encode("utf-8")), "bytes,",
          "sha256", hashlib.sha256(LINE.encode("utf-8")).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
