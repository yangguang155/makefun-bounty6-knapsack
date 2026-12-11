# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 6).

Bounty: 0/1 Knapsack Blitz: Fastest Solver Wins
(make.fun slug: u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Reads a batch of 0/1 knapsack instances from the single input file in
/input (<id>.in) and writes one line per case with the exact optimal
total value to /output/<id>.out:

    T
    N W
    w1 v1
    ...
    wN vN
    (repeated per case)

Standard input is closed and standard output is not read in the grading
sandbox, so the program reads and writes files instead.

Python 3.13, standard library only, no network. Fast buffered I/O
(read the whole file at once + a single int parse).

The solver is EXACT (never a heuristic). Per case it picks the cheapest
exact method by estimated cost:

  * meet-in-the-middle when N <= 34 (2^(N/2) subsets per half, sorted
    right half + prefix-max values + binary search);
  * weight-DP when N*W is small (classic 1-D DP, descending capacities);
  * value-DP when the total value is small (dp[v] = min weight for value v);
  * sparse Pareto-frontier DP otherwise (keeps only non-dominated
    (weight, value) states; exact, and fast when the frontier stays small).

Zero-weight items with positive value are always taken; items heavier than
W or with non-positive value are dropped before solving. All arithmetic is
Python ints, so there is no overflow for large weights/values.
"""
import os
import sys
from bisect import bisect_right


def _gen_subsets(ws, vs, W):
    """All (weight, value) pairs of subsets with weight <= W."""
    out = [(0, 0)]
    for w, v in zip(ws, vs):
        out += [(sw + w, sv + v) for sw, sv in out if sw + w <= W]
    return out


def _mitm(ws, vs, W):
    """Meet-in-the-middle, exact. Best when N is small, W large."""
    n = len(ws)
    h = n // 2
    left = _gen_subsets(ws[:h], vs[:h], W)
    right = _gen_subsets(ws[h:], vs[h:], W)
    right.sort()
    rw = [w for w, _ in right]
    rv = []
    best = -1
    for _, v in right:
        if v > best:
            best = v
        rv.append(best)
    ans = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def _weight_dp(ws, vs, W):
    """Classic 1-D weight DP, exact. Best when W is small."""
    dp = [0] * (W + 1)
    for w, v in zip(ws, vs):
        prev = dp
        for cap in range(W, w - 1, -1):
            nv = prev[cap - w] + v
            if nv > prev[cap]:
                prev[cap] = nv
    return dp[W]


def _value_dp(ws, vs, W, total_v):
    """dp[v] = min weight achieving value v. Exact. Best when total value
    is small."""
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in zip(ws, vs):
        for val in range(total_v, v - 1, -1):
            nw = dp[val - v] + w
            if nw < dp[val]:
                dp[val] = nw
    ans = 0
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            ans = val
            break
    return ans


def _sparse_dp(ws, vs, W):
    """Pareto-frontier DP, exact. States are (weight, value) pairs sorted
    by weight with strictly increasing value (dominated states pruned).
    Best when neither W nor total value is small but the frontier stays
    manageable, which is the usual case for random instances."""
    from heapq import merge
    states = [(0, 0)]
    for w, v in zip(ws, vs):
        new = [(sw + w, sv + v) for sw, sv in states if sw + w <= W]
        merged = merge(states, new)
        pruned = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                pruned.append((sw, sv))
                best = sv
        states = pruned
    return states[-1][1]


def solve_one(n, W, items):
    base = 0
    ws = []
    vs = []
    for w, v in items:
        if v <= 0:
            continue
        if w <= 0:
            base += v
            continue
        if w > W:
            continue
        ws.append(w)
        vs.append(v)
    n = len(ws)
    if n == 0 or W <= 0:
        return base
    total_v = sum(vs)
    if sum(ws) <= W:
        # Everything fits: take all remaining items.
        return base + total_v
    if n <= 34:
        return base + _mitm(ws, vs, W)
    if n * W <= 3_000_000:
        return base + _weight_dp(ws, vs, W)
    if n * total_v <= 3_000_000:
        return base + _value_dp(ws, vs, W, total_v)
    return base + _sparse_dp(ws, vs, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = sorted(os.listdir(in_dir))
    in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            n = next(it)
            W = next(it)
        except StopIteration:
            break
        items = [(next(it), next(it)) for _ in range(n)]
        out.append(str(solve_one(n, W, items)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out))
        if out:
            f.write("\n")


if __name__ == "__main__":
    main()
