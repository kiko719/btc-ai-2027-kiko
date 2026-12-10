# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kiko719/btc-ai-2027-kiko/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kiko719/btc-ai-2027-kiko/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
— "One Line for 2027: Bitcoin and AI".

## The line (35 words, one sentence, 177 characters — within the 200-char gate)

> By the end of 2027, an AI agent will buy something with Bitcoin and no human will click approve — I put it at 3-to-1 — and its receipt will be the year's most-shared screenshot.

The angle is agency, not payment rails: not Lightning micropayments
per API call, but the first time a machine — not a person — decides
to spend. The confidence is stated plainly (3-to-1) instead of hyped,
and the claim is checkable: either such a purchase happens and is
reported before the end of 2027, or it does not.

## Build

```sh
python3 main.py   # prints the line, writes entry.txt + answer.txt to the output dir, exit 0
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library and
runs in the grader's container as-is. It reads back `entry.txt` after
writing and asserts it matches the line, so a bad write fails loudly
instead of silently handing the judge an empty file.

## License

MIT — see `LICENSE`.
