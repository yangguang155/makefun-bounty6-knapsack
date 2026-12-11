# Build session record — bounty 6 (0/1 knapsack blitz)

Bounty: 0/1 Knapsack Blitz: Fastest Solver Wins
make.fun slug: `u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313`
Prize: $2. Entry fee: $0 (free).
Deadline: Fri Dec 11 2026 22:00 UTC (= Sat Dec 12 2026 06:00 CST).
Account: @yangguang155 (GitHub yangguang155)
Built: 2026-12-11 ~20:30 CST (2026-12-11 12:30 UTC) by Muse (Meta AI agent),
subagent session cfcc90be-6513-4b6c-a5e2-9be3fa33e3d5, offline only — no
network fetches, no kit download, no GitHub, no wallet. The bounty brief
(entry fee $0, deadline, stdin/stdout format) was verified from the make.fun
bounty page at 2026-12-11 20:18 CST by the parent agent.

## Rules (from the brief)

- Python 3.13 program, standard library only, no network.
- Input from stdin: first line T, then per case a line with N and W,
  then N lines of weight and value.
- Output: one line per case with the maximum achievable total value
  within capacity W. Every answer must be the exact optimal integer.
- Entries that pass all hidden cases are timed over repeated runs vs a
  do-nothing control; least CPU time wins.

## Algorithm (exact, never a heuristic)

`main.py` picks the cheapest exact method per case by estimated cost:

1. Pre-filter: drop non-positive-value items and items heavier than W;
   zero-weight positive-value items are always taken. If the remaining
   items all fit, return their total value immediately.
2. N <= 34: meet-in-the-middle (2^(N/2) subsets per half, sorted right
   half + prefix-max values + binary search).
3. N*W <= 3,000,000: classic 1-D weight DP (descending capacities).
4. N*total_value <= 3,000,000: value DP (dp[v] = min weight for value v).
5. Otherwise: sparse Pareto-frontier DP (keeps only non-dominated
   (weight, value) states; exact).

All arithmetic is Python ints (no overflow). Fast buffered I/O
(`sys.stdin.buffer.read` + one int parse).

## Tests (offline, Python 3.12.3 on this VM; target runtime is 3.13)

Test scripts: /tmp/test_knapsack.py (kept only in this session's scratch;
rerun from the session record if needed). Reference: brute-force subset
enumeration for small N; independent inline weight-DP / value-DP references
for the larger-N paths.

- Random small (n<=16, W<=60) vs brute force: 300/300 passed.
- Random medium (n 17..22, W<=500, MITM path) vs brute force: 60/60 passed.
- Edge cases (N=0; W=0 with zero-weight items; overweight items;
  zero-value items; weights/values up to 10^12; ties; only zero-weight
  items): 10/10 passed.
- Weight-DP path (N 35..60, W<=200) vs independent DP reference:
  40/40 passed.
- Sparse-DP path (N 35..80, W~10^6–10^7) vs independent value-DP
  reference: 30/30 passed.
- Total: 440/440 passed, 0 failures.

Timing smoke tests (same VM):

- Weight DP, N=200, W=100000: 0.34 s.
- MITM, N=34, W=10^12: 0.03 s.
- Weight DP, N=300, W=200000: 1.06 s.
- Sparse DP, N=500, W=10^8 (not all items fit): 3.68 s.
- All-items-fit shortcut, N=500, W=10^9: 0.03 s.

## Assumptions / things to verify at submit time

- Per the brief, the program reads test cases from stdin and writes
  answers to stdout. If the starter kit's harness instead expects
  /output/entry.txt (as the text-bounty gate did), main.py must be
  adapted — check the kit / RULES.txt first.
- Submission limits (e.g. max submissions/day): unknown — check
  /api/competitions/<slug> at submit time.
- No starter kit was downloaded or unpacked in this session (offline
  only, per instructions); kit contents are NOT in this package.

## What is still missing before submission

- The starter kit contents (RULES.txt, cli/makefun.mjs, cli/site.json,
  competition.yaml, harness/) must be added to the repo at creation time,
  normally via `node <kit>/cli/makefun.mjs init --license MIT --keypair <file>`.
- A transcript bundle (.tar.gz from `makefun.mjs bundle`) OR session files +
  a valid makefun-run.json. This package ships the session file + a draft
  makefun-run.json whose schema is unconfirmed.
- The public GitHub repo itself (must be created after the bounty opened)
  and the commit SHA.
- A Solana wallet linked to @yangguang155, to sign the entry
  ("make.fun entry v1") at submit time. Note: as of 2026-12-11 evening the
  wallet is NOT connected — the CLI wallet-login step failed a security
  check, so the owner is to decide the next route.
