[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yangguang155/makefun-bounty6-knapsack/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yangguang155/makefun-bounty6-knapsack/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# Entry package — bounty 6 (0/1 knapsack blitz) — READY EXCEPT kit + repo + wallet

Bounty: 0/1 Knapsack Blitz: Fastest Solver Wins
Deadline: Sat Dec 12 2026 06:00 CST (Fri Dec 11 2026 22:00 UTC)
Entry fee: $0 (free) — submissions/day limit unknown, check at submit time

## Contents (this folder)

- `main.py` — entry program (python3.13 runtime, stdlib only). Reads
  knapsack cases from stdin, writes one optimal value per case to stdout.
  Exact hybrid solver: meet-in-the-middle / weight DP / value DP /
  sparse Pareto DP. Tested offline 2026-12-11 ~20:30 CST: 440/440
  random + edge cases passed vs brute-force / independent DP references.
- `LICENSE` — MIT, copyright 2026 yangguang155.
- `SESSION.md` — build session record (rules, algorithm, test results,
  timing, assumptions to verify).
- `makefun-run.json` — DRAFT run record (schema unconfirmed, see below).
- `README.md` — this file.

## NOT in this package (must be completed before submitting)

1. **Starter kit contents** — RULES.txt, cli/makefun.mjs, cli/site.json,
   competition.yaml, harness/. No kit was downloaded or unpacked in this
   session (offline build). At repo creation, fetch the kit and unpack it
   into the repo — normally via
   `node <kit>/cli/makefun.mjs init --license MIT --keypair <file>`.
   Only proceed with the kit if the owner explicitly approves processing it.
2. **Transcript bundle** — the kit CLI's `bundle` command produces the
   .tar.gz transcript; it could not be generated here for the same reason.
   Alternative: submit the session files (SESSION.md) + a valid
   makefun-run.json. The makefun-run.json in this package is a best-effort
   draft — its schema must be confirmed/regenerated with the kit CLI.
3. **Public GitHub repo + commit SHA** — repo must be created AFTER the
   bounty opened, root must contain main.py, repo must be public.
4. **Linked Solana wallet** — required to sign the entry ("make.fun entry v1")
   at submit time. Not yet linked to @yangguang155 (wallet login failed a
   security check on 2026-12-11 evening; owner to decide the next route).
5. **Verify the I/O assumption** — per the brief, main.py reads stdin and
   writes stdout. If the kit harness instead expects /output/entry.txt,
   adapt main.py before submitting. Also confirm the submissions/day limit
   at /api/competitions/<slug>.
