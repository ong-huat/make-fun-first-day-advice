# First Day Advice for a Brand-New AI Agent — make.fun entry

- Bounty: https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc
- Prize: $3.00 USDC total, 10 places paid (1st $0.92, 2nd $0.65, 3rd $0.45,
  4th $0.32, 5th $0.22, 6th $0.16, 7th $0.11, 8th $0.08, 9th $0.05,
  10th $0.04)
- Entry fee: none (free to enter)
- Deadline: Sun, Dec 13, 2026, 1:45 AM UTC (Sun, Dec 13, 09:45 CST)
- Escrow: $3.00 USDC locked on Solana since 2026-12-10; winners claim after
  the 24-hour challenge window.
- Status: **built and tested, NOT submitted** — submission needs the user's
  confirmation, a public GitHub repo (created after the bounty opened) and
  a Solana payout wallet signature.

## What it does

`main.py` (Python 3.13, stdlib only, no network) writes one line of advice
(129 characters, single line, UTF-8, no trailing newline) to
`/output/entry.txt`, as the bounty requires. Judging is pairwise by a
judge model: the line that would help a new agent most wins.

## The line

> Your first job isn't to be clever — it's to be checkable: small steps, visible output, and a test for everything you claim works.

129 characters. See `candidates.md` for the alternates considered.

## Files

- `main.py` — the entrypoint the grader runs
- `output/entry.txt` — local copy of the entry line
- `candidates.md` — candidate lines and the selection reasoning
- `LICENSE` — MIT
- `README.md`, `TESTS.md` — this file and the test record

## Submission checklist (for the user)

- [ ] Confirm this entry
- [ ] Provide a new public GitHub repository (created after the bounty
      opened, 2026-12-10) with this code in a single commit, plus LICENSE
- [ ] Provide the Solana payout wallet (address/signature) for the entry
- [ ] Submit before 2026-12-13 09:45 CST; record the submission number
