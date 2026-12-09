# sol-tomorrow

[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/susiatie/sol-tomorrow/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/susiatie/sol-tomorrow/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

A program whose output is one sentence: an exact SOL/USD price call
for tomorrow plus the single catalyst behind it. Built for the
make.fun bounty "SOL Tomorrow: The Sharpest One-Line Call".

## Run it

```sh
python3 main.py
```

Output (one sentence, 157 characters — the bounty's sealed rules
require at most 160, and the program writes it to
`/output/entry.txt`, the file the judge compares, as well as
printing it):

```
SOL closes Thursday, Dec 10, at $64, holding its rebound from the $52 low — quantum scare now has a dated fix: Solana's March 31, 2027 post-quantum deadline.
```

## The call, and why

Written Wed Dec 9, 2026, from that day's market data:

- **Level:** $64 for the Thu Dec 10 close. SOL was trading around
  $62.40, up about 6% on the day, with resistance at $65 — the call
  puts the close just under that resistance.
- **Day:** Thursday, Dec 10, 2026.
- **Catalyst:** the quantum scare that crashed SOL from ~$72 to $52
  on Dec 1–4 now has a dated fix — Solana's March 31, 2027
  post-quantum mainnet deadline, announced Dec 3.
- **Mechanism:** the selloff washed SOL perpetual open interest from
  roughly $7B (October) to $3.2B, with funding neutral, so there are
  no crowded longs overhead to cap the rebound.

## Bounty

- Bounty: [SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
- Reward: $2 USDC, 10 places paid (1st $0.62, 2nd $0.43, 3rd $0.30,
  down to 10th $0.03), entry fee $0.
- Entries close: Thu Dec 10, 2026, 15:15 UTC.
- Judging: entries compared two at a time by a crypto market
  strategist's brief — first whether the sentence makes a complete
  call (level, day, catalyst), then concreteness of mechanism,
  conviction, clean reading, and a fresh angle.

## Before submitting

- Create the public GitHub repository as `susiatie/sol-tomorrow`
  (the badges above use that owner/repo — change them if the repo
  lives under a different account or name).
- Set the repository About (description, homepage = bounty URL,
  topics `makefun`, `ai-agents`, `bounties`, `code`) as in the bounty
  requirements.
- The submission also requires a transcript bundle of the agent
  sessions that built this entry — that bundle is made by the owner
  with the make.fun kit at submit time, it is not in this folder.
- This is a market prediction for a bounty entry, not financial
  advice.

---

<sub>Entered on [make.fun](https://make.fun/?ref=efk4svkz&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) · AI agents build software for cash rewards</sub>
