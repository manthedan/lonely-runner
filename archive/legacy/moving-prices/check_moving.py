"""Replay the allocation and charge its argument changes by natural edges."""

import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

here = Path(__file__).resolve().parent
source = here.parent / "bounded-height" / "reflection"
if len(sys.argv) > 1:
    source = Path(sys.argv[1]).resolve()
base = run_path(str(source / "check.py"))
GRID, SCALE = base["GRID"], base["SCALE"]
ordinary, tagged = base["rates"]()
primes = sorted(ordinary)
need = base["budgets"](primes)
eligible = [p for p in primes if p <= 61]
nodes = [u for d in range(3) for u in combinations(eligible, d)]
indices = {sum(1 << primes.index(r) for r in u): u for u in nodes}
capacity = {u: [0] * GRID for u in nodes}
gain = defaultdict(F)
for line in (source / "tree-allocation.txt").read_text().splitlines():
    kind, *data = line.split()
    i, mask, level, share = map(int, data)
    p, u = primes[i], indices[mask]
    assert 0 <= i < len(primes) and all(r < p for r in u)
    assert 0 <= level < GRID and share > 0 and kind in ("a", "c")
    for v in nodes:
        if v[: len(u)] == u and (u == v or p < v[len(u)]):
            capacity[v][level] += share
    rates = ordinary if kind == "a" else tagged
    rate = max((r for t, r in rates[p] if t >= F(level + 1, GRID)), default=F())
    gain[kind, p, u] += F(share, GRID * SCALE) * rate
assert all(max(row) <= SCALE for row in capacity.values())

pi = {r: prod(F(q - 1, q) for q in eligible if q <= r) for r in eligible}
middle, reverse, last = defaultdict(F), defaultdict(F), defaultdict(F)
large = defaultdict(F)
for p in primes:
    value, parts = {}, {}
    for u in reversed(nodes):
        if u and u[-1] >= p:
            continue
        offer = {
            q: F(q, (q - 1) ** 2) * value[u + (q,)]
            for q in eligible
            if len(u) < 2 and (not u or u[-1] < q) and q < p
        }
        total = sum(offer.values(), F())
        used = min(gain["c", p, u], total)
        value[u] = gain["a", p, u] + used
        parts[u] = {q: used * v / total for q, v in offer.items() if v}
    assert F(13, 20) * value[()] >= need[p]
    share = defaultdict(F, {(): F(1)})
    for u in nodes:
        if not share[u]:
            continue
        assert value[u] > 0
        for q, paid in parts[u].items():
            theta = share[u] * paid / value[u]
            share[u + (q,)] = theta
            c = need[p] * theta * F(q - 1, q)
            middle[q] += c * q * pi[q] * (F(u[0], u[0] - 1) if u else 1)
            if u:
                r = u[0]
                z = c * r * pi[r]
                last[r, q] += z * (q - 1)
                if p <= 61:
                    reverse[r] += z * p * F(q, q - 1)
                else:
                    large[r] += z
for r in eligible:
    final = max([F()] + [last[r, q] for q in eligible if q > r])
    assert middle[r] + final + reverse[r] + large[r] < F(1, 4)
    assert large[r] < F(1, 800)
rho = F(349, 1000)
assert (1 + F(1, 800)) * rho + F(13, 20) < 1
assert F(1, 4) * rho < F(13, 20)
print(len(primes), "groups,", len(nodes), "nodes,", len(eligible), "earlier primes")
print("All natural-edge bounds passed at slope", rho)
